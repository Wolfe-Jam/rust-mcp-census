"""Two pies of the whole MCP Registry, drawn from a census snapshot as one SVG file.

Left: the servers that list a package and those that don't. Right: the packages, by type.
Standard library only. census.py calls svg() each time it builds the README.
"""
import datetime
import math

# npm red, PyPI blue, containers teal, MCPB near-white (MCP is black and white),
# Rust orange (true rust is too close to npm red), .NET purple.
KNOWN = [("npm", "npm", "JavaScript", "#CB3837"), ("pypi", "PyPI", "Python", "#3775A9"),
         ("oci", "OCI", "containers", "#00a888"), ("mcpb", "MCPB", "bundles", "#d8d8d8"),
         ("cargo", "cargo", "Rust", "#F07F22"), ("nuget", "NuGet", ".NET", "#8f6cf0")]
GREY = "#9c9c9c"


def _pt(cx, cy, r, a):
    return cx + r * math.sin(a), cy - r * math.cos(a)


def _pie(cx, cy, r, parts):
    a, out, total = 0, "", sum(v for v, _ in parts)
    for v, colour in parts:
        b = a + 2 * math.pi * v / total
        (x, y), (X, Y) = _pt(cx, cy, r, a), _pt(cx, cy, r, b)
        out += (f'<path d="M{cx},{cy}L{x:.2f},{y:.2f}A{r},{r} 0 {int(b - a > math.pi)} 1 {X:.2f},{Y:.2f}Z" '
                f'fill="{colour}" stroke="#191919" stroke-width="2"/>')
        a = b
    return out


def _t(x, y, s, size, colour="#efefef", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{s}</text>')


SPLIT_FROM = "2027-01-03"  # the first weekly count that splits the servers with no package


def problem(snap):
    """Why the chart can't be drawn from this snapshot, or "" if it can. A package type the chart doesn't
    know, or counts that don't add up, stop the run: the chart is never drawn wrong or with a type dropped."""
    P, T = snap.get("package_types") or {}, snap.get("registry_servers")
    unknown = set(P) - {k for k, *_ in KNOWN}
    if unknown:
        return f"new package type(s) {sorted(unknown)}: add them to KNOWN in src/pies.py with a colour"
    if type(T) is not int or T <= 0 or not P or any(type(v) is not int or v < 0 for v in P.values()) or sum(P.values()) <= 0:
        return f"registry counts don't add up: {T} servers, package types {P}"
    no = snap.get("registry_no_package", T - sum(P.values()))
    if type(no) is not int or not 0 <= no < T:
        return f"servers with no package ({no}) must be from 0 to below the {T} servers"
    by = snap.get("registry_no_package_by")
    if by is None and snap.get("date", "") >= SPLIT_FROM:
        return f"from {SPLIT_FROM} a snapshot must split the servers with no package (registry_no_package_by)"
    if by is not None and "registry_no_package" not in snap:
        return "a snapshot with the no-package split must also have registry_no_package"
    nd = snap.get("registry_no_package_neither_deprecated")
    if by is not None and type(by) is dict and nd is not None and (type(nd) is not int or not 0 <= nd <= by.get("neither", -1)):
        return f"deprecated servers listing neither ({nd}) must be from 0 to the {by.get('neither')} listing neither"
    if by is not None and (type(by) is not dict or set(by) != {"remote", "website", "neither"}
                           or any(type(v) is not int or v < 0 for v in by.values()) or sum(by.values()) != no):
        return f"the no-package split {by} must be remote, website and neither, adding up to {no}"
    return ""


def svg(snap):
    """The chart as an SVG document. Stops (SystemExit) when problem() names one."""
    why = problem(snap)
    if why:
        raise SystemExit(f"pies.py: {why}")
    P, T = snap["package_types"], snap["registry_servers"]
    S = sum(P.values())
    exact = "registry_no_package" in snap
    no = snap["registry_no_package"] if exact else T - S
    listed = T - no
    day = datetime.date.fromisoformat(snap["date"])
    o = _t(80, 96, "What's in the MCP Registry?", 52, weight=700) + _t(80, 140, f"{T:,} servers on {day:%B} {day.day}, {day.year}", 26, GREY)
    e = _pt(290, 480, 210, 2 * math.pi * listed / T)
    o += f'<path d="M290,270L800,270M{e[0]:.1f},{e[1]:.1f}L800,690" stroke="#5a5a5a" stroke-width="2"/>'
    o += _t(80, 214, "All servers", 28, weight=600) + _pie(290, 480, 210, [(listed, "#7a7a7a"), (no, "#383838")])
    # Each label sits at the middle of its own wedge, so it stays on it whatever the split.
    for share, label, mid in [(listed / T, "list a package", math.pi * listed / T),
                              (no / T, "no package", 2 * math.pi * listed / T + math.pi * no / T)]:
        x, y = _pt(290, 480, 120, mid)
        o += (_t(round(x), round(y) - 4, f"{share:.0%}", 46, weight=700, anchor="middle")
              + _t(round(x), round(y) + 29, label, 21, anchor="middle"))
    o += _t(590, 214, "The packages, by type", 28, weight=600) + _pie(800, 480, 210, [(P.get(k, 0), c) for k, _, _, c in KNOWN])
    y = 318
    for k, name, label, colour in KNOWN:
        o += (f'<rect x="1060" y="{y - 20}" width="22" height="22" rx="4" fill="{colour}"/>' + _t(1098, y, name, 27, weight=600)
              + _t(1200, y, label, 23, GREY) + _t(1430, y, f"{P.get(k, 0):,}", 27, anchor="end")
              + _t(1530, y, f"{P.get(k, 0) / S:.1%}", 23, GREY, anchor="end"))
        y += 60
    note = ("A server with two package types counts under each type. Deprecated servers included." if exact else
            "A server with two package types counts under both, so “no package” is slightly higher than shown. Deprecated servers included.")
    o += _t(80, 790, note, 21, GREY)
    o += _t(80, 828, "Source: official MCP Registry, counted by github.com/Wolfe-Jam/rust-mcp-census", 21, GREY)
    return ('<svg width="1600" height="900" viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg">'
            '<style>text{font-family:Inter,"Helvetica Neue",Arial,sans-serif;font-variant-numeric:tabular-nums}</style>'
            f'<rect width="1600" height="900" fill="#191919"/>{o}</svg>\n')
