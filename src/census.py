#!/usr/bin/env python3
"""The Rust MCP Census: every server in the official MCP Registry that ships a cargo (crates.io) package.

Usage:
    python3 src/census.py            # collect today's snapshot into data/, then rebuild README.md, the registry chart and latest.json
    python3 src/census.py --readme   # rebuild README.md, the registry chart and latest.json from the newest snapshot in data/
    python3 src/census.py --check    # check the newest snapshot's shape (CI)

Public data only: the MCP Registry API (registry.modelcontextprotocol.io) and, for owner, stars and
repo facts (licence, language, topics, homepage, fork, created), the GitHub API through the `gh` CLI
when it is installed (skipped otherwise).
Standard library only.
"""
import collections
import csv
import datetime
import json
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

import pies

REGISTRY = "https://registry.modelcontextprotocol.io/v0/servers"
OFFICIAL = "io.modelcontextprotocol.registry/official"
CARGO_LIVE = "2026-07-13"  # registry v1.8.0, the release that added cargo
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "rust-mcp-census"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def latest_servers():
    """Every server in the registry, latest version only."""
    cursor = None
    while True:
        q = {"limit": "100", "version": "latest"}
        if cursor:
            q["cursor"] = cursor
        d = get(REGISTRY + "?" + urllib.parse.urlencode(q))
        yield from d.get("servers", [])
        cursor = d.get("metadata", {}).get("nextCursor")
        if not cursor:
            return


def package_types(server):
    return sorted({p.get("registryType") for p in server.get("packages") or [] if p.get("registryType")})


def first_cargo_date(name):
    """The publish date of the first version that shipped a cargo package."""
    d = get(f"{REGISTRY}/{urllib.parse.quote(name, safe='')}/versions")
    dates = [s.get("_meta", {}).get(OFFICIAL, {}).get("publishedAt", "")[:10]
             for s in d.get("servers", []) if "cargo" in package_types(s["server"])]
    return min(x for x in dates if x)


GITHUB_URL = re.compile(r"(?:git\+)?https?://(?:www\.)?github\.com/([\w.-]+)(?:/([\w.-]+))?", re.I)


def github_account(url):
    """The account and repo a GitHub URL names, in any https shape; ("", "") for anything else."""
    m = GITHUB_URL.match((url or "").strip())
    if not m or m[1] in (".", ".."):
        return "", ""
    repo = (m[2] or "").removesuffix(".git")
    return m[1], "" if repo in ("", ".", "..") else repo


def gh_api(path, jq, n, required):
    """(fields, status): status is "ok", "missing" (HTTP 404) or "failed" (anything else, a reply of the
    wrong shape included). The reply must have n tab-separated fields, the first `required` of them
    non-empty; the rest may be empty (a repo with no licence or homepage is still found)."""
    r = subprocess.run(["gh", "api", path, "--jq", jq], capture_output=True, text=True)
    fields = r.stdout.rstrip("\n").split("\t")
    if r.returncode == 0 and len(fields) == n and all(fields[:required]):
        return fields, "ok"
    return "", "missing" if "HTTP 404" in r.stderr else "failed"


# Repo facts that say what a project is (licence, language, topics, homepage, fork, created), not how active it is.
REPO_JQ = ('[.owner.login, .owner.type, .stargazers_count, (.license.spdx_id // ""), (.language // ""),'
           ' ((.topics // []) | join(",")), (.homepage // ""), .fork, (.created_at // "")[:10]] | @tsv')
NO_FACTS = {"license": "", "language": "", "topics": "", "homepage": "", "fork": "", "repo_created": ""}


def github_info(repo_url):
    """(owner, type, stars, lookup, facts). facts: NO_FACTS's keys, filled when the repo was found. lookup: "repo" (found) · "account" (repo gone, account found) ·
    "missing" (GitHub answered 404 for both) · "skipped" (gh unavailable or failing) · "" (not a GitHub repo)."""
    account, repo = github_account(repo_url)
    if not account:
        return "", "", "", "", NO_FACTS
    if not shutil.which("gh"):
        return "", "", "", "skipped", NO_FACTS
    if repo:
        out, status = gh_api(f"repos/{account}/{repo}", REPO_JQ, 9, 3)
        if status == "ok":
            owner, otype, stars, *facts = out
            facts = dict(zip(NO_FACTS, facts))
            facts["fork"] = facts["fork"] == "true"
            return owner, otype, int(stars), "repo", facts
        if status == "failed":
            return "", "", "", "skipped", NO_FACTS
    out, status = gh_api(f"users/{account}", "[.login,.type]|@tsv", 2, 2)
    if status == "ok":
        owner, otype = out
        return owner, otype, "", "account", NO_FACTS
    return "", "", "", "missing" if status == "missing" else "skipped", NO_FACTS


def transport_type(package):
    """The package's transport type as a string, "" when the entry has none or an odd shape."""
    t = package.get("transport")
    t = t.get("type") if isinstance(t, dict) else t
    return t if isinstance(t, str) else ""


def collect():
    total, active, no_package, types, rows = 0, 0, 0, collections.Counter(), []
    no_package_by, neither_deprecated = {"remote": 0, "website": 0, "neither": 0}, 0
    for s in latest_servers():
        total += 1
        srv = s["server"]
        status = s.get("_meta", {}).get(OFFICIAL, {}).get("status", "")
        active += status == "active"
        t = package_types(srv)
        no_package += not t
        if not t:  # what a listing with no package offers instead; a remote URL counts first
            kind = "remote" if srv.get("remotes") else "website" if (srv.get("websiteUrl") or "").strip() else "neither"
            no_package_by[kind] += 1
            neither_deprecated += kind == "neither" and status == "deprecated"
        for x in t:
            types[x] += 1
        if "cargo" not in t:
            continue
        repo = (srv.get("repository") or {}).get("url", "")
        crate = next((p.get("identifier") for p in srv.get("packages") or [] if p.get("registryType") == "cargo"), "")
        owner, otype, stars, lookup, facts = github_info(repo)
        cargo_pkg = next((p for p in srv.get("packages") or [] if p.get("registryType") == "cargo"), {})
        rows.append({
            "name": srv["name"], "version": srv.get("version", ""), "status": status, "first_cargo": first_cargo_date(srv["name"]),
            "packages": "+".join(t), "crate": crate, "repo": repo,
            "owner": owner, "owner_type": otype, "stars": stars, "github": lookup, **facts,
            "transport": transport_type(cargo_pkg), "remotes": len(srv.get("remotes") or []),
            "description": (srv.get("description") or "").strip(),
        })
    rows.sort(key=lambda r: (r["first_cargo"], r["name"]))
    return {"date": datetime.date.today().isoformat(), "registry_servers": total, "registry_active": active,
            "registry_no_package": no_package, "registry_no_package_by": no_package_by,
            "registry_no_package_neither_deprecated": neither_deprecated,
            "package_types": dict(types.most_common()), "cargo_live": CARGO_LIVE, "servers": rows}


def newest():
    """The newest dated snapshot in data/ (never latest.json, which lives at the repo root)."""
    return sorted(DATA.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].json"))[-1]


def save(snap):
    DATA.mkdir(exist_ok=True)
    (DATA / f"{snap['date']}.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False) + "\n")
    with open(DATA / f"{snap['date']}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(snap["servers"][0].keys()))
        w.writeheader()
        w.writerows(snap["servers"])


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def week_start(date):
    """The Sunday that starts the week (Sunday to Saturday) holding this date."""
    d = datetime.date.fromisoformat(date)
    return (d - datetime.timedelta(days=(d.weekday() + 1) % 7)).isoformat()


def pkgs(packages):
    return " + ".join(f"`{x}`" for x in packages.split("+"))


def no_package_line(snap):
    """The README line splitting the servers with no package by what they list instead. Snapshots before
    pies.SPLIT_FROM may not have the split: then no line."""
    by = snap.get("registry_no_package_by")
    if not by:
        return []
    neither = f"**{by['neither']:,}** neither"
    if by["neither"] and snap.get("registry_no_package_neither_deprecated") == by["neither"]:
        neither += " (all deprecated)"
    return [f"Of the {snap['registry_no_package']:,} servers with no package, **{by['remote']:,}** list a remote URL to connect to, "
            f"**{by['website']:,}** only a website, and {neither}. The registry's "
            "[requirements](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/server-json/official-registry-requirements.md) "
            "ask a listing for a package, a remote URL or a website.", ""]


def readme(snap):
    deprecated = [r for r in snap["servers"] if r.get("status", "active") != "active"]
    rows = [r for r in snap["servers"] if r.get("status", "active") == "active"]
    n = len(rows)
    today = datetime.date.fromisoformat(snap["date"])
    # The last complete week (Sunday to Saturday), the same weeks as the "By week" table.
    last_start = datetime.date.fromisoformat(week_start(snap["date"])) - datetime.timedelta(days=7)
    last_end = last_start + datetime.timedelta(days=6)
    in_week = lambda r: last_start.isoformat() <= r["first_cargo"] <= last_end.isoformat()
    by_month = collections.Counter(r["first_cargo"][:7] for r in rows)
    by_week = collections.Counter(week_start(r["first_cargo"]) for r in rows)
    # One owner per GitHub account (logins are case-insensitive). An owner GitHub didn't return is keyed by the
    # account its repo URL names; only a server with no GitHub repo falls back to its registry namespace, also
    # folded to lower case. A lookup that couldn't run (no gh, an API error) is "not looked up", never "not found".
    owner_type, unfound, unchecked = {}, set(), set()
    for r in rows:
        account = github_account(r["repo"])[0]
        key = (r["owner"] or account or r["name"].split("/")[0]).lower()
        owner_type[key] = owner_type.get(key) or r["owner_type"]
        if account and not r["owner"]:
            (unchecked if r.get("github") == "skipped" else unfound).add(key)
    owners = set(owner_type)
    people = sum(t == "User" for t in owner_type.values())
    orgs = sum(t == "Organization" for t in owner_type.values())
    unfound = {k for k in unfound if not owner_type[k]}
    unchecked = {k for k in unchecked - unfound if not owner_type[k]}
    elsewhere = len(owners) - people - orgs - len(unfound) - len(unchecked)
    first = rows[0]["first_cargo"]
    last = max(r["first_cargo"] for r in rows)
    days = (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(snap["cargo_live"])).days
    mix = collections.Counter(r["packages"] for r in rows)
    day_label = f"{today.day} {today:%B %Y}"

    out = [f"# The Rust MCP Census", "",
           "Every server in the official [MCP Registry](https://registry.modelcontextprotocol.io) that ships a **cargo** (crates.io) package, counted each week.", "",
           f"## {day_label}: {n} servers", "",
           f"- **{n}** active servers list a cargo package, out of {snap['registry_active']:,} active servers in the registry ({snap['registry_servers']:,} entries, deprecated included)."
           + (f" {len(deprecated)} more cargo servers are deprecated." if deprecated else ""),
           f"- **{len(owners)}** owners: {people} people and {orgs} organisations on GitHub"
           + (f", {len(unfound)} whose GitHub repo wasn't found" if unfound else "")
           + (f", {len(unchecked)} not looked up on GitHub" if unchecked else "")
           + (f", {elsewhere} elsewhere." if elsewhere else "."),
           f"- Cargo has been accepted in production since registry v1.8.0 ({snap['cargo_live']}). The first cargo server arrived on {first}; the latest on {last} ({days} days).",
           f"- **+{sum(in_week(r) for r in rows)}** new last week ({last_start} to {last_end}).", "",
           "## The whole registry", "", "Every server in the registry, Rust or not, by the package types it lists. Redrawn from each week's count.", "",
           "![What's in the MCP Registry: servers that list a package, and the packages by type](registry-pies.svg)", "",
           *no_package_line(snap),
           "## By week", "", "Weeks run Sunday to Saturday.", "", "| Week of | New | Total |", "|---|---|---|"]
    total = 0
    for w in sorted(by_week):
        total += by_week[w]
        out.append(f"| {w}{' (so far)' if w == week_start(snap['date']) else ''} | {by_week[w]} | {total} |")
    out += ["", "## By month", "", "| Month | New | Total |", "|---|---|---|"]
    total = 0
    for m in sorted(by_month):
        total += by_month[m]
        out.append(f"| {datetime.date.fromisoformat(m + '-01').strftime('%b %Y')} | {by_month[m]} | {total} |")
    out += ["", "## How they ship", "", "| Packages | Servers |", "|---|---|"]
    for k, v in mix.most_common():
        out.append(f"| {pkgs(k)} | {v} |")
    out += ["", "Many Rust MCP servers list another way (npm, an MCP bundle or a container) and don't appear here. This census counts servers that list a cargo package.", ""]
    new = [r for r in rows if in_week(r)]
    out += [f"## New last week ({len(new)})", "", "| First cargo | Server | What it does |", "|---|---|---|"]
    for r in reversed(new):
        link = f"[`{r['name']}`]({r['repo']})" if r["repo"] else f"`{r['name']}`"
        out.append(f"| {r['first_cargo']} | {link} | {cell(r['description'])} |")
    out += ["", f"## All {n}", "", "| # | First cargo | Server | Crate | Packages | ★ | What it does |", "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        link = f"[`{r['name']}`]({r['repo']})" if r["repo"] else f"`{r['name']}`"
        crate = f"[{r['crate']}](https://crates.io/crates/{r['crate']})" if r["crate"] else ""
        out.append(f"| {i} | {r['first_cargo']} | {link} | {crate} | {pkgs(r['packages'])} | {r['stars']} | {cell(r['description'])} |")
    if deprecated:
        out += ["", f"## Deprecated ({len(deprecated)})", "", "Marked deprecated in the registry, so not counted above.", ""]
        out += [f"- `{r['name']}` (first cargo {r['first_cargo']})" for r in deprecated]
    out += ["", "## Method", "",
            f"- **Source:** the registry API (`/v0/servers?version=latest`, then `/v0/servers/{{name}}/versions` for the first version with a cargo package). Owner and stars from the GitHub API. Snapshot taken {snap['date']}.",
            "- **Counted:** active servers whose latest version lists a package with `registryType: cargo`. Servers that list only `npm`, `pypi`, `oci`, `mcpb` or `nuget` are not counted, whatever language they are written in. A server that listed cargo in an earlier version but not its latest is not counted.",
            "- **Dates** are the registry's `publishedAt`, in UTC.",
            "- **What it does** is each author's own description from the registry, unedited.",
            "- **Stars** are shown, not ranked. Nothing here judges a server.",
            f"- **Data:** [`data/{snap['date']}.json`](data/{snap['date']}.json) and [`data/{snap['date']}.csv`](data/{snap['date']}.csv). One snapshot per day; earlier days are never overwritten. The newest is always at [`latest.json`](https://raw.githubusercontent.com/Wolfe-Jam/rust-mcp-census/main/latest.json).",
            "- **Run it yourself:** `python3 src/census.py` (Python 3.9+, standard library; `gh` for owner and stars). One crawl a week, on Sundays (started by hand through [a GitHub Action](.github/workflows/weekly.yml)), with the User-Agent `rust-mcp-census`.",
            "- Cargo support in the registry: [modelcontextprotocol/registry#1207](https://github.com/modelcontextprotocol/registry/pull/1207).", "",
            "## Background", "",
            "[An MCP Story about Rust](https://wolfejam.dev/blog/rust-mcp-story): how cargo got into the registry.", ""]
    (ROOT / "registry-pies.svg").write_text(pies.svg(snap))
    # One fixed link to the newest count: the same snapshot as data/<date>.json.
    (ROOT / "latest.json").write_text(json.dumps(snap, indent=1, ensure_ascii=False) + "\n")
    (ROOT / "README.md").write_text("\n".join(out))


FACTS_FROM = "2026-12-27"  # the first snapshot that carries the repo facts
FIELDS = ["name", "version", "status", "first_cargo", "packages", "crate", "repo", "owner", "owner_type", "stars",
          "github", "license", "language", "topics", "homepage", "fork", "repo_created", "transport", "remotes",
          "description"]
STRINGS = ["license", "language", "topics", "homepage", "transport"]


def is_date(text):
    if type(text) is not str or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        return bool(datetime.date.fromisoformat(text))
    except ValueError:
        return False


def check(snap):
    """Problems with a snapshot's shape. Every row has the same fields; from FACTS_FROM (or once the repo facts
    appear), exactly FIELDS, no more: activity and usage never go in the public data. The facts have their types."""
    rows, problems = snap.get("servers") or [], []
    if not rows:
        return ["no servers in the snapshot"]
    keys = list(rows[0])
    if (snap.get("date", "") >= FACTS_FROM or "license" in keys) and keys != FIELDS:
        return [f"fields are {keys}, expected {FIELDS}"]
    for r in rows:
        name = r.get("name", "?")
        if list(r) != keys:
            problems.append(f"{name}: fields differ from the first row's")
            continue
        if "license" not in r:
            continue
        bad = [k for k in STRINGS if type(r[k]) is not str]
        bad += [] if type(r["fork"]) is bool or r["fork"] == "" else ["fork"]
        bad += [] if type(r["remotes"]) is int and r["remotes"] >= 0 else ["remotes"]
        if not (r["repo_created"] == "" or is_date(r["repo_created"])):
            bad.append("repo_created")
        if bad:
            problems.append(f"{name}: wrong type or value for {', '.join(bad)}")
    return problems


def main():
    if "--check" in sys.argv:
        problems = check(json.loads(newest().read_text()))
        print("\n".join(problems) or "snapshot shape ok")
        sys.exit(1 if problems else 0)
    if "--readme" in sys.argv:
        snap = json.loads(newest().read_text())
    else:
        snap = collect()
        why = pies.problem(snap)
        if why:  # before save(): a stopped run leaves nothing to commit
            sys.exit(f"census: {why}")
        save(snap)
    readme(snap)
    print(f"{snap['date']}: {len(snap['servers'])} cargo servers of {snap['registry_servers']}")


if __name__ == "__main__":
    main()
