# The Rust MCP Census

Every server in the official [MCP Registry](https://registry.modelcontextprotocol.io) that ships a **cargo** (crates.io) package, counted each week.

## 27 December 2026: 243 servers

- **243** active servers list a cargo package, out of 106,504 active servers in the registry (108,164 entries, deprecated included). 3 more cargo servers are deprecated.
- **196** owners: 126 people and 64 organisations on GitHub, 1 whose GitHub repo wasn't found, 5 elsewhere.
- Cargo has been accepted in production since registry v1.8.0 (2026-07-13). The first cargo server arrived on 2026-07-13; the latest on 2026-12-27 (167 days).
- **+22** new last week (2026-12-20 to 2026-12-26).

## The whole registry

Every server in the registry, Rust or not, by the package types it lists. Redrawn from each week's count.

![What's in the MCP Registry: servers that list a package, and the packages by type](registry-pies.svg)

## By week

Weeks run Sunday to Saturday.

| Week of | New | Total |
|---|---|---|
| 2026-07-12 | 7 | 7 |
| 2026-07-19 | 3 | 10 |
| 2026-07-26 | 6 | 16 |
| 2026-08-02 | 7 | 23 |
| 2026-08-09 | 3 | 26 |
| 2026-08-16 | 2 | 28 |
| 2026-08-23 | 7 | 35 |
| 2026-08-30 | 6 | 41 |
| 2026-09-06 | 7 | 48 |
| 2026-09-13 | 5 | 53 |
| 2026-09-20 | 6 | 59 |
| 2026-09-27 | 7 | 66 |
| 2026-10-04 | 4 | 70 |
| 2026-10-11 | 14 | 84 |
| 2026-10-18 | 12 | 96 |
| 2026-10-25 | 9 | 105 |
| 2026-11-01 | 13 | 118 |
| 2026-11-08 | 12 | 130 |
| 2026-11-15 | 22 | 152 |
| 2026-11-22 | 22 | 174 |
| 2026-11-29 | 18 | 192 |
| 2026-12-06 | 15 | 207 |
| 2026-12-13 | 11 | 218 |
| 2026-12-20 | 22 | 240 |
| 2026-12-27 (so far) | 3 | 243 |

## By month

| Month | New | Total |
|---|---|---|
| Jul 2026 | 15 | 15 |
| Aug 2026 | 20 | 35 |
| Sep 2026 | 27 | 62 |
| Oct 2026 | 43 | 105 |
| Nov 2026 | 74 | 179 |
| Dec 2026 | 64 | 243 |

## How they ship

| Packages | Servers |
|---|---|
| `cargo` | 203 |
| `cargo` + `npm` | 12 |
| `cargo` + `mcpb` | 8 |
| `cargo` + `npm` + `pypi` | 6 |
| `cargo` + `oci` | 5 |
| `cargo` + `npm` + `oci` | 4 |
| `cargo` + `mcpb` + `npm` | 2 |
| `cargo` + `pypi` | 1 |
| `cargo` + `mcpb` + `npm` + `oci` + `pypi` | 1 |
| `cargo` + `mcpb` + `oci` | 1 |

Many Rust MCP servers list another way (npm, an MCP bundle or a container) and don't appear here. This census counts servers that list a cargo package.

## New last week (22)

| First cargo | Server | What it does |
|---|---|---|
| 2026-12-26 | [`io.github.elfenomenokim/katokbridge`](https://github.com/elfenomenokim/katokbridge) | Read recent KakaoTalk chats on Windows, Mac, or Android. Sending is off by default. |
| 2026-12-26 | [`io.github.MattFor/vita-mcp`](https://github.com/MattFor/vita-mcp) | Lets AI agents use a PlayStation Vita: deploy homebrew, screenshots, input, logs, crashes, files |
| 2026-12-26 | [`io.github.Krshs90/rattle-guard`](https://github.com/Krshs90/rattle-guard) | Finds Rattle contracts that say too little, and shows wrong answers they would accept. |
| 2026-12-26 | [`io.github.Aureliolo/steamship`](https://github.com/Aureliolo/steamship) | Check your Steam game's build and upload it with Valve's steamcmd, to a test branch by default. |
| 2026-12-26 | [`io.github.AVilums/vid-eds-mcp`](https://github.com/AVilums/vid-eds-mcp) | Unofficial access to Latvia’s VID EDS reports, tax documents, attachments and draft preparation. |
| 2026-12-25 | [`io.github.danielxxomg/bak`](https://github.com/danielxxomg/bak-cli) | Local-first AI agent config history, redacted diffs, and guarded restore via stdio MCP. |
| 2026-12-25 | [`io.github.capysys/fastlsp`](https://github.com/capysys/fastlsp) | Persistent polyglot LSP daemon and MCP server that keeps language servers warm for coding agents. |
| 2026-12-25 | [`io.github.bgokden/agentplan`](https://github.com/bgokden/agentplan) | A persistent, visual planning workspace for any AI agent |
| 2026-12-25 | [`com.tacive/tacive`](https://github.com/tacive/tacive) | Governed MCP gateway for databases, APIs, and MCP servers—zero credentials in context. |
| 2026-12-23 | [`io.github.zeeshanalico/logscan-mcp`](https://github.com/zeeshanalico/logscan) | Summarize huge log files into a few patterns that fit a token budget, rare errors first. |
| 2026-12-23 | [`io.github.AnandaAp/rustport`](https://github.com/AnandaAp/rustport) | Scan React/Vue/Svelte/Angular/Node/Python/Go/C/C++/C# apps, convert UI, port to 8 Rust frameworks. |
| 2026-12-23 | [`io.github.Aeron/graphlite-mcp`](https://github.com/Aeron/graphlite-mcp) | Local code graph MCP server and CLI for AI agents. |
| 2026-12-22 | [`io.github.renew-engine/renew-mcp`](https://github.com/renew-engine/renew) | Build, test, run headless and screenshot renew game projects; process assets; read engine docs. |
| 2026-12-22 | [`io.github.goedelsoup/yidam`](https://github.com/goedelsoup/yidam) | Search, read and walk the graph of a git-backed yidam knowledge corpus over stdio. |
| 2026-12-22 | [`io.github.abt-nz/mcp-lazy-gateway`](https://github.com/abt-nz/mcp-lazy-gateway) | One stdio server, four tools, any number of child MCP servers on demand; policy and audit log. |
| 2026-12-22 | [`io.github.Mayaskara25/linux-desktop-mcp`](https://github.com/Mayaskara25/linux-computer-use-mcp) | Native Linux & Wayland computer-use MCP server using AT-SPI2 accessibility trees and /dev/uinput. |
| 2026-12-21 | [`io.github.vinit-s-shinde/ripseek`](https://github.com/vinit-s-shinde/ripseek) | Offline Rust CLI and stdio MCP server for code search, AST maps, impact, and edits. |
| 2026-12-21 | [`io.github.silentnoisehun/microscope-memory`](https://github.com/silentnoisehun/microscope-memory) | Hierarchical cognitive memory engine for AI agents with an MCP stdio server. |
| 2026-12-21 | [`io.github.mantou132/browser4agent`](https://github.com/mantou132/browser4agent) | Control your real Chrome, Edge, or Firefox browser with site-specific page tools over local MCP. |
| 2026-12-21 | [`com.tensorust/throng`](https://gitlab.com/mattbusel/throng) | Coding agents, verified fresh tests and content-aware caching for repository runtime assets. |
| 2026-12-20 | [`io.github.Kiborgik/parallel-thinking`](https://github.com/Kiborgik/parallel-thinking-mcp) | Compare alternatives, test competing hypotheses and track evidence in a local MCP server. |
| 2026-12-20 | [`io.github.Bijay-Shre-stha/refdesk`](https://github.com/Bijay-Shre-stha/refdesk) | Read-only search over docs indexed on your machine, including your Cargo.lock crate versions. |

## All 243

| # | First cargo | Server | Crate | Packages | ★ | What it does |
|---|---|---|---|---|---|---|
| 1 | 2026-07-13 | [`io.github.VoidNullable/lific`](https://github.com/VoidNullable/lific) | [lific](https://crates.io/crates/lific) | `cargo` | 135 | Claim issues across parallel agents and resume work from a project briefing. Local SQLite storage. |
| 2 | 2026-07-14 | [`io.github.ltspace/dowse`](https://github.com/ltspace/dowse) | [dowse](https://crates.io/crates/dowse) | `cargo` | 54 | Fast local full-text search for Windows files (tantivy + jieba), exposed to AI agents over MCP. |
| 3 | 2026-07-14 | [`io.github.ojhermann-org/ferric-fred-mcp`](https://github.com/ojhermann-org/ferric-fred) | [ferric-fred-mcp](https://crates.io/crates/ferric-fred-mcp) | `cargo` | 1 | MCP server for FRED (Federal Reserve Economic Data): full read API plus GeoFRED, 34 tools. |
| 4 | 2026-07-17 | [`io.github.Liohtml/matomo-mcp`](https://github.com/Liohtml/matomo-mcp) | [matomo-mcp](https://crates.io/crates/matomo-mcp) | `cargo` + `oci` | 0 | Curated read-only Matomo Analytics tools: traffic, pages, referrers, e-commerce, real-time & more. |
| 5 | 2026-07-17 | [`io.github.Liohtml/sistrix-mcp`](https://github.com/Liohtml/sistrix-mcp) | [sistrix-mcp](https://crates.io/crates/sistrix-mcp) | `cargo` + `oci` | 0 | Curated SISTRIX SEO tools: visibility, rankings, keywords, backlinks, AI visibility, Amazon data. |
| 6 | 2026-07-18 | [`io.github.singhpratech/notepatra-mcp`](https://github.com/singhpratech/notepatra) | [notepatra-mcp](https://crates.io/crates/notepatra-mcp) | `cargo` | 9 | Notepatra editor MCP server — 35 tools; every write human-approved in the editor; local-only. |
| 7 | 2026-07-18 | [`one.faf/rust-faf-mcp`](https://github.com/Wolfe-Jam/rust-faf-mcp) | [rust-faf-mcp](https://crates.io/crates/rust-faf-mcp) | `cargo` + `npm` | 5 | Persistent project context — Rust-native MCP server. IANA-registered .faf format. |
| 8 | 2026-07-19 | [`io.github.brechanbech/sec-mcp`](https://github.com/brechanbech/sec-mcp) | [sec-mcp](https://crates.io/crates/sec-mcp) | `cargo` | 0 | Rust MCP server for SEC EDGAR data — company filings, financial concepts, and company info |
| 9 | 2026-07-19 | [`io.github.brechanbech/xojo-mcp`](https://github.com/brechanbech/xojo-mcp) | [xojo-mcp](https://crates.io/crates/xojo-mcp) | `cargo` | 0 | MCP server for controlling the Xojo IDE on macOS |
| 10 | 2026-07-20 | [`io.github.patchloom/patchloom`](https://github.com/patchloom/patchloom) | [patchloom](https://crates.io/crates/patchloom) | `cargo` + `npm` | 23 | Agent-safe structured edits: JSON/YAML/TOML/md/AST, dry-run, batch/tx. Not a filesystem MCP. |
| 11 | 2026-07-28 | [`io.github.lacs-project/sysknife`](https://github.com/lacs-project/sysknife) | [sysknife-cli](https://crates.io/crates/sysknife-cli) | `cargo` | 360 | Administers Linux via typed, approval-gated actions with an Ed25519-signed audit trail. |
| 12 | 2026-07-28 | [`io.github.protostatis/unbrowser`](https://github.com/protostatis/unbrowser) | [unbrowser](https://crates.io/crates/unbrowser) | `cargo` + `pypi` | 18 | Chrome-free MCP web access for agents with low-token page maps and browser escalation hints. |
| 13 | 2026-07-29 | [`io.github.Wolfe-Jam/mcp-better`](https://github.com/Wolfe-Jam/mcp-better) | [mcp-better](https://crates.io/crates/mcp-better) | `cargo` + `npm` | 2 | A working MCP server in Rust, a textbook for MCP 2026-07-28, and registry entries made plugins. |
| 14 | 2026-07-29 | [`io.github.klNuno/fast-mcp-ssh`](https://github.com/klNuno/fast-mcp-ssh) | [fast-mcp-ssh](https://crates.io/crates/fast-mcp-ssh) | `cargo` | 7 | SSH for AI agents: commands, file copies and long jobs in one tool. One Rust binary. |
| 15 | 2026-07-31 | [`io.github.Mapika/portview`](https://github.com/Mapika/portview) | [portview](https://crates.io/crates/portview) | `cargo` | 63 | See what's on your ports, the processes behind them, and diagnose conflicts and leaks. |
| 16 | 2026-08-01 | [`io.github.morluto/leantoken`](https://github.com/morluto/leantoken) | [leantoken](https://crates.io/crates/leantoken) | `cargo` | 209 | Token-bounded repository context for coding agents over MCP. |
| 17 | 2026-08-02 | [`io.github.smbcloudXYZ/xcrs`](https://github.com/smbcloudXYZ/smbcloud-cli) | [xcrs](https://crates.io/crates/xcrs) | `cargo` | 16 | MCP tools for testing mobile and TV apps on iOS simulators, Android phones, and Apple/Android TV. |
| 18 | 2026-08-05 | [`io.github.koshak01/tidex6-mcp-local`](https://github.com/koshak01/tidex6) | [tidex6-mcp-local](https://crates.io/crates/tidex6-mcp-local) | `cargo` | 1 | Private USDC/USDT payments on Solana: hidden amounts, unlinkable, optional auditor. |
| 19 | 2026-08-05 | [`io.github.mahabubul470/gpp`](https://github.com/mahabubul470/gpp) | [gpp-cli](https://crates.io/crates/gpp-cli) | `cargo` | 2 | Project knowledge graph with history-checked belief staleness, changeset proposals, cost reporting |
| 20 | 2026-08-06 | [`io.github.aurumflux20/effectfence`](https://github.com/aurumflux20/effectfence) | [effectfence](https://crates.io/crates/effectfence) | `cargo` + `npm` | 0 | Stops agents double-firing side effects: 1,000 racing duplicates, exactly one execution. |
| 21 | 2026-08-07 | [`io.github.tenequm/pond`](https://github.com/tenequm/pond) | [pond-db](https://crates.io/crates/pond-db) | `cargo` | 117 | Lossless archive and search for AI agent sessions across clients, exposed to agents over MCP. |
| 22 | 2026-08-08 | [`io.github.MauricioPerera/kite-lite`](https://github.com/MauricioPerera/kite-lite) | [kite-lite](https://crates.io/crates/kite-lite) | `cargo` | 0 | Fetch, parse, screenshot and browse pages via MCP without a real browser -- no JS execution. |
| 23 | 2026-08-08 | [`io.github.NexQL-OSS/nexql-mcp`](https://github.com/NexQL-OSS/mcp) | [nexql-mcp](https://crates.io/crates/nexql-mcp) | `cargo` + `npm` | 0 | Postgres MCP server: schema-aware SQL exploration and tuning. Read-only by default. |
| 24 | 2026-08-09 | [`io.github.sandbanks/agentic_ssh`](https://github.com/sandbanks/agentic_ssh) | [agentic_ssh](https://crates.io/crates/agentic_ssh) | `cargo` | 6 | High-performance (Rust), token-efficient, and asynchronous SSH orchestrations for AI agents. |
| 25 | 2026-08-11 | [`io.github.asanabrial/leteo`](https://github.com/asanabrial/leteo) | [leteo](https://crates.io/crates/leteo) | `cargo` + `npm` | 4 | Persistent memory for AI coding agents: one Rust binary, one local SQLite database. |
| 26 | 2026-08-14 | [`io.github.deed-lang/deed`](https://github.com/deed-lang/deed) | [deed-lang](https://crates.io/crates/deed-lang) | `cargo` | 10 | Contract-first language and MCP server for capability-aware code and patch review. |
| 27 | 2026-08-19 | [`io.github.verivus-oss/sqry`](https://github.com/verivus-oss/sqry) | [sqry-mcp](https://crates.io/crates/sqry-mcp) | `cargo` + `oci` | 33 | AST-based semantic code search: 39 tools over 37 languages. Call tracing and impact analysis. |
| 28 | 2026-08-21 | [`io.github.tombaldwin/ebman`](https://github.com/tombaldwin/ebman) | [ebman](https://crates.io/crates/ebman) | `cargo` | 1 | MCP server for AWS Elastic Beanstalk: read the fleet; --allow-writes adds two-phase writes. |
| 29 | 2026-08-23 | [`io.github.nhatvu148/video-transcriber-mcp`](https://github.com/nhatvu148/video-transcriber-mcp-rs) | [video-transcriber-mcp](https://crates.io/crates/video-transcriber-mcp) | `cargo` | 22 | Transcribe videos from 1000+ platforms or local files offline, and search across every transcript |
| 30 | 2026-08-23 | [`io.github.ojuschugh1/sqz`](https://github.com/ojuschugh1/sqz) | [sqz-mcp](https://crates.io/crates/sqz-mcp) | `cargo` | 687 | Pre-injection context compression for coding agents. Zero LLM calls, zero telemetry, offline-safe. |
| 31 | 2026-08-26 | [`io.github.oxyplay/wyd`](https://github.com/oxyplay/wyd) | [wyd](https://crates.io/crates/wyd) | `cargo` | 7 | Local runtime provenance for coding agents. Inspect sessions and explain which one owns a process. |
| 32 | 2026-08-27 | [`io.github.QAtlasHub/doiget`](https://github.com/QAtlasHub/doiget) | [doiget-cli](https://crates.io/crates/doiget-cli) | `cargo` + `mcpb` |  | OA-first paper fetcher: DOIs/arXiv IDs to local PDFs + metadata via Open Access APIs. |
| 33 | 2026-08-27 | [`io.github.husk-security/husk`](https://github.com/husk-security/husk) | [husk-sec](https://crates.io/crates/husk-sec) | `cargo` + `npm` | 7 | Local-first defensive scanner for vulnerable dependencies, leaked secrets, and risky agent configs |
| 34 | 2026-08-28 | [`io.github.MatthewSherlin/mushroomdb`](https://github.com/MatthewSherlin/mushroomdb) | [mushroomdb-cli](https://crates.io/crates/mushroomdb-cli) | `cargo` + `npm` | 6 | Embedded graph database for agents: declare association rules once, edges maintain themselves. |
| 35 | 2026-08-28 | [`io.github.underpass-ai/kmp`](https://github.com/underpass-ai/kmp) | [kmp-mcp](https://crates.io/crates/kmp-mcp) | `cargo` + `mcpb` | 0 | Local-first agent memory that preserves what happened, when and why |
| 36 | 2026-09-02 | [`io.github.joshiii-xyz/basalt`](https://github.com/joshiii-xyz/basalt) | [basalt-db](https://crates.io/crates/basalt-db) | `cargo` | 1 | Local SQL workspaces with bounded, recoverable writes for coding agents. |
| 37 | 2026-09-04 | [`io.github.AbduljabbarBXR/cornea`](https://github.com/AbduljabbarBXR/cornea) | [cornea](https://crates.io/crates/cornea) | `cargo` | 1 | Deterministic visual inspection for AI agents. Overlap, overflow, contrast, quality. |
| 38 | 2026-09-04 | [`si.sigit/cli`](https://github.com/getsigit/si) | [sigit-si-cli](https://crates.io/crates/sigit-si-cli) | `cargo` | 9 | Run sigit.si locally: browse repos, search code, manage PRs, issues, and Cloud Sessions. |
| 39 | 2026-09-05 | [`io.github.adrianov/abcop`](https://github.com/adrianov/abcop) | [abcop](https://crates.io/crates/abcop) | `cargo` | 2 | ABC complexity gate for AI-written code with an MCP inspection tool. |
| 40 | 2026-09-05 | [`io.github.adrianov/rrubocop`](https://github.com/adrianov/rrubocop) | [rrubocop](https://crates.io/crates/rrubocop) | `cargo` | 2 | Fast RuboCop-compatible Ruby linter with MCP inspect and autocorrect tools. |
| 41 | 2026-09-05 | [`io.github.ugur-murat-alt/agz-rust-coder`](https://github.com/ugur-murat-alt/agz-rust-coder) | [agz-rust-coder](https://crates.io/crates/agz-rust-coder) | `cargo` | 2 | Bounded, source-write-free Rust correctness tools grounded in Cargo and rustc output. |
| 42 | 2026-09-07 | [`io.github.daffa2555/razor`](https://github.com/daffa2555/Tokenectomy) | [tokenectomy](https://crates.io/crates/tokenectomy) | `cargo` | 6 | Autonomous log surgery & secret redaction MCP server for AI coding agents. |
| 43 | 2026-09-07 | [`io.github.tarides/sudo-proxy`](https://github.com/tarides/sudo-proxy) | [sudo-proxy](https://crates.io/crates/sudo-proxy) | `cargo` + `mcpb` | 1 | Privileged command execution proxy with human approval via pkexec or sudo |
| 44 | 2026-09-08 | [`io.github.4lador/leantime-mcp`](https://github.com/4lador/leantime-mcp) | [leantime-mcp](https://crates.io/crates/leantime-mcp) | `cargo` | 1 | Unofficial MCP server for Leantime: 43 agent-first tools, backup/restore, dry-run validation |
| 45 | 2026-09-09 | [`tech.melodium/melodium-mcp`](https://gitlab.com/melodium/melodium) | [melodium-mcp](https://crates.io/crates/melodium-mcp) | `cargo` |  | MCP server exposing Mélodium program validation and reference lookup |
| 46 | 2026-09-10 | [`dev.ilien.svipall/mcp`](https://github.com/ilien-dev/svipall) | [svipall](https://crates.io/crates/svipall) | `cargo` + `npm` + `oci` | 24 | Read any page past its anti-bot wall, crawl sites, search without an API key, solve captchas locally |
| 47 | 2026-09-11 | [`io.github.ugur-murat-alt/agz-rust-mcp`](https://github.com/ugur-murat-alt/agz-rust-mcp) | [agz-rust-mcp](https://crates.io/crates/agz-rust-mcp) | `cargo` | 2 | Bounded, source-write-free Rust correctness tools grounded in Cargo and rustc output. |
| 48 | 2026-09-12 | [`io.github.ECD5A/tkach-security`](https://github.com/ECD5A/Tkach-Security) | [tkach-mcp](https://crates.io/crates/tkach-mcp) | `cargo` | 1 | Fail-closed MCP adapter for untrusted model output over a local Tkach runtime. |
| 49 | 2026-09-14 | [`io.github.factum-project/factum`](https://github.com/factum-project/factum) | [factum-mcp](https://crates.io/crates/factum-mcp) | `cargo` | 3 | Auditable memory for AI agents: provenance, cascade retraction, conflict refusal |
| 50 | 2026-09-16 | [`io.github.jolars/deixis`](https://github.com/jolars/deixis) | [deixis](https://crates.io/crates/deixis) | `cargo` | 2 | Typed LSP operations for MCP clients. |
| 51 | 2026-09-17 | [`io.github.gridhra/atx-mcp`](https://github.com/gridhra/atx-mcp) | [atx-mcp](https://crates.io/crates/atx-mcp) | `cargo` + `npm` + `oci` | 0 | Deterministic, non-generative image transform MCP server: reproducible recipes, immutable originals. |
| 52 | 2026-09-18 | [`io.github.eabz/tirith`](https://github.com/eabz/tirith) | [tirith-mcp](https://crates.io/crates/tirith-mcp) | `cargo` | 4 | Coordination server for parallel coding agents: claims, contracts, notices, and memory notes. |
| 53 | 2026-09-19 | [`io.github.grayclayton/aetre-mcp`](https://github.com/grayclayton/aetre) | [aetre-mcp](https://crates.io/crates/aetre-mcp) | `cargo` + `oci` | 0 | Decision-theoretic triage and fail-closed agent gating: 32 tools over stdio. |
| 54 | 2026-09-20 | [`io.github.croviatrust/causari`](https://github.com/croviatrust/causari) | [causari](https://crates.io/crates/causari) | `cargo` | 9 | Records the prompt, model and files an agent declared for a line. It does not prove who typed it. |
| 55 | 2026-09-21 | [`app.mochify/mochify`](https://github.com/getmochify/mochify-cli) | [mochify](https://crates.io/crates/mochify) | `cargo` | 1 | Image and PDF toolkit: convert to AVIF/WebP/JXL, resize, crop, remove backgrounds, optimize PDFs. |
| 56 | 2026-09-24 | [`io.github.devops-infinity/ownpg`](https://github.com/devops-infinity/ownpg-releases) | [ownpg](https://crates.io/crates/ownpg) | `cargo` + `mcpb` | 0 | PostgreSQL DBA tools over MCP, for the full life of a database. |
| 57 | 2026-09-24 | [`io.github.naw103/foremerge`](https://github.com/naw103/foremerge) | [foremerge](https://crates.io/crates/foremerge) | `cargo` | 414 | Coordinate parallel coding agents, above Git |
| 58 | 2026-09-26 | [`io.github.damejeras/agentchan`](https://github.com/damejeras/agentchan) | [agentchan](https://crates.io/crates/agentchan) | `cargo` | 0 | Lets one coding agent talk to another: Claude Code, Codex or Grok |
| 59 | 2026-09-26 | [`io.github.fluxgit-hq/fluxgit-mcp-server`](https://github.com/fluxgit-hq/fluxgit-mcp-server) | [fluxgit-mcp-sidecar](https://crates.io/crates/fluxgit-mcp-sidecar) | `cargo` | 0 | Safety-first Git MCP server: rich read tools plus human-approved FluxGit operation proposals. |
| 60 | 2026-09-27 | [`io.github.brechanbech/forgejo-mcp-rs`](https://github.com/brechanbech/forgejo-mcp-rs) | [forgejo-mcp-rs](https://crates.io/crates/forgejo-mcp-rs) | `cargo` | 2 | Model Context Protocol server for Forgejo, Codeberg and Gitea, in Rust |
| 61 | 2026-09-27 | [`io.github.harisnopen/diavlos`](https://github.com/harisnopen/diavlos) | [diavlos](https://crates.io/crates/diavlos) | `cargo` | 3 | Signed messages between AI agents. Dangerous actions wait for a human-signed approval. |
| 62 | 2026-09-28 | [`io.github.JAAvila-Of/vivac`](https://github.com/JAAvila-Of/vivac) | [vivac](https://crates.io/crates/vivac) | `cargo` | 1 | Provenance tree for coding agents: where you are, why, and what was already decided |
| 63 | 2026-10-01 | [`io.github.damejeras/agentgrasp`](https://github.com/damejeras/agentgrasp) | [agentgrasp](https://crates.io/crates/agentgrasp) | `cargo` | 0 | Yes/no questions about local files, and relevant-file search, with TypeSafe Jev |
| 64 | 2026-10-02 | [`io.github.MykytaStel/repopilot`](https://github.com/MykytaStel/repopilot) | [repopilot](https://crates.io/crates/repopilot) | `cargo` + `npm` | 29 | Local, deterministic review of Git changes: weakened tests and CI gates, risky flows, blast radius. |
| 65 | 2026-10-02 | [`io.github.joowani/tree-sitter-mcp-server`](https://github.com/joowani/tree-sitter-mcp-server) | [tree-sitter-mcp-server](https://crates.io/crates/tree-sitter-mcp-server) | `cargo` + `npm` | 0 | Parse code into Tree-sitter ASTs to see node kinds, field names, and positions |
| 66 | 2026-10-03 | [`io.github.openreadout/openreadout`](https://github.com/openreadout/openreadout) | [openreadout](https://crates.io/crates/openreadout) | `cargo` + `mcpb` + `npm` | 26 | Read raw lab-instrument files offline: metadata, previews, integrity checks, open-format export. |
| 67 | 2026-10-04 | [`io.github.aleksUIX/pixellint`](https://github.com/aleksUIX/pixellint) | [pixellint-mcp](https://crates.io/crates/pixellint-mcp) | `cargo` | 3 | Validate pixels, postbacks, conversion API payloads, and tracking URLs with spec-backed findings. |
| 68 | 2026-10-04 | [`io.github.craftbag/craftbag-mcp`](https://github.com/craftbag/craftbag) | [craftbag-mcp](https://crates.io/crates/craftbag-mcp) | `cargo` | 2 | MCP server to list, load, explain, and validate Agent Skills. |
| 69 | 2026-10-06 | [`io.github.Tavrin/saccade`](https://github.com/Tavrin/saccade) | [saccade](https://crates.io/crates/saccade) | `cargo` | 0 | Perceptual visual regression, image evidence inspection and bounded decision proposals. |
| 70 | 2026-10-10 | [`io.github.yrangana/fm-mcp`](https://github.com/yrangana/fm-mcp) | [fm-mcp](https://crates.io/crates/fm-mcp) | `cargo` | 5 | Delegate summarising, extraction, classification and OCR to the macOS 27 on-device model. |
| 71 | 2026-10-11 | [`io.github.moreno-omar/mcp-obsidian`](https://github.com/moreno-omar/mcp_obsidian) | [mcp-obsidian](https://crates.io/crates/mcp-obsidian) | `cargo` | 0 | Search an Obsidian vault by tag, term and wikilink graph. Read-only, deterministic, no embeddings. |
| 72 | 2026-10-11 | [`io.github.nrupala/codetopo`](https://github.com/nrupala/codetopo) | [codetopo-mcp](https://crates.io/crates/codetopo-mcp) | `cargo` | 4 | Domain-blind code graphs for AI agents: symbols, calls, blast radius, proof-checked snapshots. |
| 73 | 2026-10-11 | [`io.github.smbcloudXYZ/ascapi`](https://github.com/smbcloudXYZ/smbcloud-ascapi) | [smbcloud-ascapi-cli](https://crates.io/crates/smbcloud-ascapi-cli) | `cargo` | 9 | Forget Fastlane, this is the app stores coolest API. |
| 74 | 2026-10-12 | [`io.github.scrapertweeter3-prog/flatrate-math`](https://github.com/scrapertweeter3-prog/mcp-flatratemath) | [flatrate-math](https://crates.io/crates/flatrate-math) | `cargo` | 0 | Benchmark math for flat-rate software subscriptions against a fully loaded senior hire. |
| 75 | 2026-10-13 | [`io.github.Blackcat-Informatics/purrassist`](https://github.com/Blackcat-Informatics/purrassist) | [purrassist-cli](https://crates.io/crates/purrassist-cli) | `cargo` | 1 | Recovers intent from imperfect AI output: JSON, tool calls, names, paths and Markdown edits. |
| 76 | 2026-10-14 | [`io.github.est57/echoproof`](https://github.com/est57/echoproof) | [echoproof](https://crates.io/crates/echoproof) | `cargo` | 0 | Replay real HTTP traffic against base and changed builds; flag behavior changes the intent omits. |
| 77 | 2026-10-14 | [`io.github.leidarljos/ljos`](https://github.com/leidarljos/ljos) | [ljos](https://crates.io/crates/ljos) | `cargo` | 0 | Local memory, a work tracker and a shell-command guard shared by coding runners on one machine. |
| 78 | 2026-10-15 | [`org.renyi-lang/renyi`](https://github.com/renyi-lang/renyi) | [renyi](https://crates.io/crates/renyi) | `cargo` | 3 | Check, format, run and test Renyi programs; the project map with effects, diffs and chunks. |
| 79 | 2026-10-17 | [`io.github.arifulislamat/database-mcp-libsql`](https://github.com/arifulislamat/database-mcp) | [database-mcp-rs-libsql](https://crates.io/crates/database-mcp-rs-libsql) | `cargo` + `npm` + `pypi` | 5 | MCP server for libSQL/Turso, local or remote. Read-only by default, row caps, timeouts. |
| 80 | 2026-10-17 | [`io.github.arifulislamat/database-mcp-mariadb`](https://github.com/arifulislamat/database-mcp) | [database-mcp-rs-mariadb](https://crates.io/crates/database-mcp-rs-mariadb) | `cargo` + `npm` + `pypi` | 5 | MCP server for MariaDB. Read-only by default, row caps, timeouts, secrets never logged. |
| 81 | 2026-10-17 | [`io.github.arifulislamat/database-mcp-mysql`](https://github.com/arifulislamat/database-mcp) | [database-mcp-rs-mysql](https://crates.io/crates/database-mcp-rs-mysql) | `cargo` + `npm` + `pypi` | 5 | MCP server for MySQL. Read-only by default, row caps, statement timeouts, secrets never logged. |
| 82 | 2026-10-17 | [`io.github.arifulislamat/database-mcp-postgres`](https://github.com/arifulislamat/database-mcp) | [database-mcp-rs-postgres](https://crates.io/crates/database-mcp-rs-postgres) | `cargo` + `npm` + `pypi` | 5 | MCP server for PostgreSQL. Read-only by default, row caps, timeouts, secrets never logged. |
| 83 | 2026-10-17 | [`io.github.arifulislamat/database-mcp-sqlite`](https://github.com/arifulislamat/database-mcp) | [database-mcp-rs-sqlite](https://crates.io/crates/database-mcp-rs-sqlite) | `cargo` + `npm` + `pypi` | 5 | MCP server for SQLite databases. Read-only by default, row caps, statement timeouts. |
| 84 | 2026-10-17 | [`io.github.fatsearch/fats`](https://github.com/fatsearch/fatsearch) | [fatsearch](https://crates.io/crates/fatsearch) | `cargo` | 163 | Web pages, PDFs and documents as small, clean, cached Markdown for AI agents |
| 85 | 2026-10-18 | [`io.github.4DA-Systems/victauri`](https://github.com/4DA-Systems/victauri) | [victauri-cli](https://crates.io/crates/victauri-cli) | `cargo` | 9 | In-process MCP server for Tauri apps: DOM, IPC with bodies, Rust state, SQLite. Debug builds only. |
| 86 | 2026-10-18 | [`io.github.Ezra-Black/rekey`](https://github.com/Ezra-Black/rekey) | [rekey](https://crates.io/crates/rekey) | `cargo` | 3 | Rotate API keys across AWS, GitLab, Cloudflare, OpenAI & more. Secrets never reach the model. |
| 87 | 2026-10-19 | [`io.github.G36maid/moodle-mcp`](https://github.com/G36maid/moodle-mcp) | [moodle-mcp](https://crates.io/crates/moodle-mcp) | `cargo` | 35 | Moodle LMS for LLM agents — courses, assignments, files, submissions in one static binary. |
| 88 | 2026-10-20 | [`io.github.AppachiTech/suvadu`](https://github.com/AppachiTech/suvadu) | [suvadu](https://crates.io/crates/suvadu) | `cargo` | 135 | Local shell history and AI agent sessions over MCP: search commands, failures, risk and git changes |
| 89 | 2026-10-20 | [`io.github.emmanuel-defreitas/gpui-agentation`](https://github.com/emmanuel-defreitas/gpui-agentation) | [gpui-agentation](https://crates.io/crates/gpui-agentation) | `cargo` | 3 | Read and manage development annotations from a local GPUI app. |
| 90 | 2026-10-20 | [`io.github.marcomq/mq-bridge`](https://github.com/marcomq/mq-bridge) | [mq-bridge-app](https://crates.io/crates/mq-bridge-app) | `cargo` + `oci` | 30 | Move data between 15+ databases, queues and files at high throughput, without it entering context |
| 91 | 2026-10-23 | [`io.github.PSCatLabs/pscat`](https://github.com/PSCatLabs/pscat) | [pscat](https://crates.io/crates/pscat) | `cargo` | 3 | PostScript for precision and imagination: render PostScript documents and art to PNG, SVG or PDF |
| 92 | 2026-10-23 | [`io.github.abelreqma/oxiploitability-mcp`](https://github.com/abelreqma/oxiploitability-mcp) | [oxiploitability-mcp](https://crates.io/crates/oxiploitability-mcp) | `cargo` | 0 | Sourced, evidence-aware CVE research for CVEs, products, SBOMs and images via NVD, EPSS, KEV, OSV. |
| 93 | 2026-10-23 | [`io.github.triplexanalytics/triplex-mcp`](https://github.com/triplexanalytics/triplex) | [triplex-mcp](https://crates.io/crates/triplex-mcp) | `cargo` | 0 | Infer and validate schema contracts on local CSV, TSV and JSON Lines files. No network access. |
| 94 | 2026-10-24 | [`io.github.MikkoParkkola/nab`](https://github.com/MikkoParkkola/nab) | [nab](https://crates.io/crates/nab) | `cargo` | 20 | Token-optimized HTTP client for LLMs: fetches any URL as clean markdown. CLI and MCP server. |
| 95 | 2026-10-24 | [`io.github.oxygenframe/oxframe`](https://github.com/oxygenframe/oxframe-cli) | [oxframe-cli](https://crates.io/crates/oxframe-cli) | `cargo` | 2 | Make videos from code: check scenes frame by frame, inspect nodes, render a frame, search the docs. |
| 96 | 2026-10-24 | [`io.github.semlith/semlith`](https://github.com/semlith/semlith) | [semlith](https://crates.io/crates/semlith) | `cargo` | 15 | Local search over your code and documents for AI agents. |
| 97 | 2026-10-26 | [`io.github.godot-pty/gpty`](https://github.com/godot-pty/gpty) | [gpty](https://crates.io/crates/gpty) | `cargo` | 80 | Spawn panes, inject input and read output in a tiling terminal workspace |
| 98 | 2026-10-27 | [`io.github.devops-infinity/ownsearch`](https://github.com/devops-infinity/ownsearch) | [ownsearch](https://crates.io/crates/ownsearch) | `cargo` + `npm` |  | Quality-ranked SearXNG search over MCP with local fleet state, scoring, and merged results. |
| 99 | 2026-10-27 | [`io.github.emanuele-em/kanzo`](https://github.com/emanuele-em/kanzo) | [kanzo](https://crates.io/crates/kanzo) | `cargo` | 1532 | Self-hosted kanban for humans and agents. One 4 MB binary, starts in 2 ms, zero setup. |
| 100 | 2026-10-27 | [`io.github.ermoluk/mcp-warden`](https://github.com/ermoluk/mcp-warden) | [mcp-warden](https://crates.io/crates/mcp-warden) | `cargo` + `mcpb` + `npm` | 16 | Local credential broker: agents call APIs, SSH and DBs via scoped presets; secrets stay in keychain. |
| 101 | 2026-10-29 | [`io.github.kinkirill/bevy-manual-mcp`](https://github.com/kinkirill/bevy_manual_mcp) | [bevy-manual-mcp](https://crates.io/crates/bevy-manual-mcp) | `cargo` | 19 | Version-accurate Bevy API docs, Book, migration guides and examples for AI agents. |
| 102 | 2026-10-29 | `science.transaction.wai/quantum` | [wai-quantum-cli](https://crates.io/crates/wai-quantum-cli) | `cargo` |  | OpenQASM 3 programs run, checked against their intent and signed on this machine. |
| 103 | 2026-10-30 | [`io.github.dot-ASH/umbriel-mcp`](https://github.com/dot-ASH/umbriel-mcp) | [umbriel-mcp](https://crates.io/crates/umbriel-mcp) | `cargo` | 3 | Control the Umbriel Wayland compositor: windows, workspaces, input, screenshots, clipboard. |
| 104 | 2026-10-30 | [`io.github.melihbirim/pipetable`](https://github.com/melihbirim/pipetable) | [pipetable](https://crates.io/crates/pipetable) | `cargo` | 5 | Local data runtime for AI agents: query CSV, Excel, Parquet and JSON files with DuckDB SQL. |
| 105 | 2026-10-31 | [`io.github.agzyazilim/rust-mcp`](https://github.com/agzyazilim/rust-mcp) | [agz-rust-mcp](https://crates.io/crates/agz-rust-mcp) | `cargo` | 2 | Rust development tools for offline context, compiler diagnostics, focused tests and Cargo execution. |
| 106 | 2026-11-01 | [`io.github.DeSchaker/forthling`](https://github.com/DeSchaker/forthling) | [forthling-mcp](https://crates.io/crates/forthling-mcp) | `cargo` + `mcpb` | 0 | Run Forth-2012 in a sandbox: definitions stay between calls, each result shows the stacks. |
| 107 | 2026-11-01 | [`io.github.Wolfe-Jam/rust-mcp-preflight`](https://github.com/Wolfe-Jam/rust-mcp-preflight) | [rust-mcp-preflight](https://crates.io/crates/rust-mcp-preflight) | `cargo` | 0 | Check an MCP Registry listing before you publish: README line, server.json, name, namespace login. |
| 108 | 2026-11-01 | [`io.github.bug-ops/mcpls`](https://github.com/bug-ops/mcpls) | [mcpls](https://crates.io/crates/mcpls) | `cargo` | 99 | Universal MCP to LSP bridge exposing language server code intelligence as MCP tools |
| 109 | 2026-11-01 | [`io.github.yarenty/emperor-folder`](https://github.com/yarenty/emperor-folder) | [emperor-folder](https://crates.io/crates/emperor-folder) | `cargo` | 0 | List, read, search and (opt-in) write, edit and move files inside one folder, never outside it. |
| 110 | 2026-11-01 | [`io.github.yarenty/emperor-mail`](https://github.com/yarenty/emperor-mail) | [emperor-mail](https://crates.io/crates/emperor-mail) | `cargo` | 0 | Email over IMAP and SMTP: search and read messages and attachments; draft and send when switched on |
| 111 | 2026-11-01 | [`io.github.yarenty/emperor-pdf`](https://github.com/yarenty/emperor-pdf) | [emperor-pdf](https://crates.io/crates/emperor-pdf) | `cargo` | 0 | Read, search and render the PDFs in one folder; merge, extract and create them from Markdown. |
| 112 | 2026-11-01 | [`io.github.yarenty/emperor-vikunja`](https://github.com/yarenty/emperor-vikunja) | [emperor-vikunja](https://crates.io/crates/emperor-vikunja) | `cargo` | 0 | Vikunja tasks for MCP clients: list and read tasks and projects; with --writable, change them. |
| 113 | 2026-11-02 | [`io.github.JoaoCodificacoes/deckwright`](https://github.com/JoaoCodificacoes/deckwright) | [dw-mcp](https://crates.io/crates/dw-mcp) | `cargo` | 0 | Inspect PowerPoint slide state, timelines, Morph links, and package findings. |
| 114 | 2026-11-03 | [`io.github.heyyviv/web-shooter`](https://github.com/heyyviv/web-shooter) | [web-shooter](https://crates.io/crates/web-shooter) | `cargo` | 7 | Fast, low-token web reader and focused crawler. Returns ranked passages, not whole pages. |
| 115 | 2026-11-05 | [`io.github.seuros/helmsman`](https://github.com/seuros/helmsman) | [helmsman](https://crates.io/crates/helmsman) | `cargo` | 32 | Adaptive instruction server: serves agent instructions and skills tuned to the calling model |
| 116 | 2026-11-05 | [`io.github.sipemu/dbt-lineage`](https://github.com/sipemu/dbt-lineage-viewer) | [dbt-lineage](https://crates.io/crates/dbt-lineage) | `cargo` | 26 | dbt model and column lineage, downstream impact and test proposals; no warehouse or dbt compile |
| 117 | 2026-11-06 | [`io.github.noidium/parano1d-mcp`](https://github.com/noidium/parano1d-mcp) | [parano1d-mcp](https://crates.io/crates/parano1d-mcp) | `cargo` | 0 | Local Parano1d node over MCP. Read-only by default; sending needs the opt-in, capped wallet mode. |
| 118 | 2026-11-07 | [`io.github.majiayu000/markitdown-rs`](https://github.com/majiayu000/markitdown-rs) | [markitdown-rs](https://crates.io/crates/markitdown-rs) | `cargo` | 4 | Convert PDF, Word, Excel, PowerPoint, HTML, EPUB and URLs to Markdown; markitdown-mcp in Rust |
| 119 | 2026-11-08 | [`io.github.Bannawat01/devdoctor`](https://github.com/Bannawat01/DevDoctor) | [devdoctor-mcp](https://crates.io/crates/devdoctor-mcp) | `cargo` | 1 | Read-only local diagnostics for Rust, Node, Docker, ports, and environment configuration. |
| 120 | 2026-11-08 | [`io.github.assura-lang/assura`](https://github.com/assura-lang/assura) | [assura](https://crates.io/crates/assura) | `cargo` | 10 | Check Assura contracts with Z3. Returns Verified, Counterexample, or Unknown. |
| 121 | 2026-11-09 | [`ai.qompass/eigenstyle`](https://github.com/qompassai/eigenstyle) | [eigenstyle](https://crates.io/crates/eigenstyle) | `cargo` | 1 | MCP server for a personal voice profile: corpus, fingerprint, and draft-checking tools. |
| 122 | 2026-11-09 | [`io.github.seuros/skipper`](https://github.com/seuros/skipper) | [skipper](https://crates.io/crates/skipper) | `cargo` | 26 | Git and forge ops: local git via gitoxide, plus GitHub, GitLab, Gitea and Forgejo |
| 123 | 2026-11-09 | [`io.github.tombaldwin/pgman`](https://github.com/tombaldwin/pgman) | [pgman](https://crates.io/crates/pgman) | `cargo` | 0 | PostgreSQL for coding agents: schema, read-only queries, EXPLAIN, masked dumps, confirmed writes. |
| 124 | 2026-11-10 | [`io.github.teralabx/logbear`](https://github.com/teralabx/logbear) | [logbear-mcp](https://crates.io/crates/logbear-mcp) | `cargo` | 2 | Local dev server logs for coding agents: errors, runs and diffs as read-only SQL. |
| 125 | 2026-11-10 | [`io.rapidworkers/rapidworkers`](https://github.com/RapidWorkers-io/rapidworkers) | [rapidworkers-mcp](https://crates.io/crates/rapidworkers-mcp) | `cargo` + `mcpb` + `npm` + `oci` + `pypi` | 0 | Hire real people for AI data collection (photos, audio, video), app testing and microtasks. |
| 126 | 2026-11-11 | [`ai.haymon/dbmcp`](https://github.com/haymon-ai/dbmcp) | [dbmcp](https://crates.io/crates/dbmcp) | `cargo` + `npm` + `oci` | 34 | The privacy first MCP server for SQL databases. |
| 127 | 2026-11-11 | [`io.github.QiYueran-source/waymark`](https://github.com/QiYueran-source/waymark) | [waymark-mcp](https://crates.io/crates/waymark-mcp) | `cargo` | 102 | MCP server for Waymark: query and edit work items, dependencies, and trees. |
| 128 | 2026-11-11 | [`io.github.kushvinth/digimcp`](https://github.com/kushvinth/DigiMCP) | [digimcp](https://crates.io/crates/digimcp) | `cargo` | 0 | MCP server & CLI for DigiiCampus student portals: deadlines, attendance, grades, and materials. |
| 129 | 2026-11-13 | [`io.github.gohyperdev/meteo-mcp-rs`](https://github.com/gohyperdev/meteo-mcp-rs) | [meteo-mcp-rs](https://crates.io/crates/meteo-mcp-rs) | `cargo` | 1 | Rust-native Open-Meteo MCP server with an interactive MCP App weather & air quality dashboard |
| 130 | 2026-11-13 | [`io.github.stackhands/eb-stack`](https://github.com/stackhands/eb-stack) | [eb_stack](https://crates.io/crates/eb_stack) | `cargo` | 0 | Plan EasyBuild recipes, CycloneDX SBOMs, and Resolvo stack locks. |
| 131 | 2026-11-15 | [`io.github.Eagle-Logic/ctx`](https://github.com/Eagle-Logic/context) | [code-context](https://crates.io/crates/code-context) | `cargo` | 4 | Call graphs, blast radius and API-breakage gates. Every answer reports its own completeness. |
| 132 | 2026-11-16 | [`io.github.Jackpkn/apexuse`](https://github.com/Jackpkn/apexuse) | [apexuse-mcp](https://crates.io/crates/apexuse-mcp) | `cargo` | 1 | Computer Use MCP server in Rust with Accessibility, Set-of-Mark vision, OCR, and workflow memory. |
| 133 | 2026-11-16 | [`io.github.y0sif/taria-mcp`](https://github.com/y0sif/taria) | [taria-mcp](https://crates.io/crates/taria-mcp) | `cargo` | 0 | ARIA for terminals: an agent accessibility layer for TUIs. |
| 134 | 2026-11-17 | [`io.github.Cameleering/cameleer`](https://github.com/cameleering/cameleer) | [cameleer](https://crates.io/crates/cameleer) | `cargo` | 7 | Serve Camel-style routes as MCP tools with approvals, rate limits and audit; also an MCP gateway. |
| 135 | 2026-11-18 | [`ai.qompass/bloch`](https://github.com/qompassai/bloch) | [blochs](https://crates.io/crates/blochs) | `cargo` | 0 | Fleet memory MCP: cross-repo memory, trackers, idea register, lessons and roadmaps under lane law. |
| 136 | 2026-11-18 | [`ai.qompass/broadside`](https://github.com/qompassai/broadside) | [broadside-mcp](https://crates.io/crates/broadside-mcp) | `cargo` | 0 | Deterministic build, verify, and deploy MCP for qompass.ai: signed JWKS, receipts, honeypot. |
| 137 | 2026-11-18 | [`ai.qompass/cartone`](https://github.com/qompassai/cartone) | [cartone](https://crates.io/crates/cartone) | `cargo` | 0 | Generation broker MCP: job queue and per-job cost ledger over image, video, and TTS routes. |
| 138 | 2026-11-18 | [`ai.qompass/lumen`](https://github.com/qompassai/lumen) | [lumen-mcp](https://crates.io/crates/lumen-mcp) | `cargo` | 0 | Cross-media conversion engine: 2D art, 3D models and engine formats, deterministic over MCP. |
| 139 | 2026-11-18 | [`ai.qompass/phlow`](https://github.com/qompassai/phlow) | [phlow-mcp](https://crates.io/crates/phlow-mcp) | `cargo` | 0 | MCP server for the phlow agent runtime: bounded planner-coder-reviewer agent workflows. |
| 140 | 2026-11-18 | [`ai.qompass/seahawk`](https://github.com/qompassai/seahawk) | [seahawk](https://crates.io/crates/seahawk) | `cargo` | 0 | Broker for Unreal Engine's built-in MCP server: token auth, execute default-deny, op log. Lab-only. |
| 141 | 2026-11-18 | [`ai.qompass/tackle`](https://github.com/qompassai/tackle) | [tackle-mcp](https://crates.io/crates/tackle-mcp) | `cargo` | 0 | Tackle - live game-editor broker as an MCP stdio server (U1 read core, U2 write core) |
| 142 | 2026-11-18 | [`io.github.NTRanch/ache`](https://github.com/NTRanch/ache) | [ache](https://crates.io/crates/ache) | `cargo` | 1 | ache: unified haptics MCP: Lovense + Buttplug.io behind one surface, gated by decide() |
| 143 | 2026-11-18 | [`io.github.NTRanch/ardor`](https://github.com/NTRanch/ardor) | [ardor](https://crates.io/crates/ardor) | `cargo` | 0 | NTRanch maker MCP: authoring, safety gates, playtest QA and release handoffs for adult games/apps. |
| 144 | 2026-11-18 | [`io.github.NTRanch/neemu`](https://github.com/NTRanch/neemu) | [neemu](https://crates.io/crates/neemu) | `cargo` | 0 | NTRanch media-extraction MCP: screened works to faces, dialogue, acts, and torori voice cues. |
| 145 | 2026-11-18 | [`io.github.NTRanch/torogao`](https://github.com/NTRanch/torogao) | [torogao](https://crates.io/crates/torogao) | `cargo` | 0 | Torogao CLI tools: registry, MCP/A2A servers, scenes, writer, tutorials, toolbox, and conversion. |
| 146 | 2026-11-18 | [`io.github.NTRanch/torori`](https://github.com/NTRanch/torori) | [torori](https://crates.io/crates/torori) | `cargo` | 0 | NTRanch sound MCP: catalogue, library lane, pair validation, cue bundles, voice and DSP SFX lanes. |
| 147 | 2026-11-18 | [`io.github.Rayhanson-Git/enigma`](https://github.com/Rayhanson-Git/enigma) | [enigma-mcp](https://crates.io/crates/enigma-mcp) | `cargo` | 1 | Shared long-term memory for AI agents, kept as Markdown notes in an Obsidian vault. |
| 148 | 2026-11-18 | [`io.github.justinweiler/bellhound`](https://github.com/justinweiler/Bellhound) | [bellhound](https://crates.io/crates/bellhound) | `cargo` | 0 | Let the originating AI agent make phone calls without handing reasoning to a proxy model. |
| 149 | 2026-11-19 | [`io.github.AlexanderTar/ibridge`](https://github.com/AlexanderTar/ibridge-mcp) | [ibridge](https://crates.io/crates/ibridge) | `cargo` | 0 | Read, search and manage iCloud Mail, Calendar and Contacts from Claude and other MCP clients. |
| 150 | 2026-11-19 | [`io.github.HyunSeob/iphone-cli`](https://github.com/HyunSeob/iphone-cli) | [iphone-cli](https://crates.io/crates/iphone-cli) | `cargo` | 312 | Control any app on a real iPhone (iOS 27+) via accessibility tree. No Xcode or WebDriverAgent. |
| 151 | 2026-11-19 | [`io.github.glastor-core/pii-veil`](https://github.com/glastor-core/pii-veil) | [pii-veil-cli](https://crates.io/crates/pii-veil-cli) | `cargo` | 1 | Sub-millisecond reversible PII & secret anonymizer in Rust for LLMs, agents, and MCP |
| 152 | 2026-11-19 | [`io.github.huseyininnc/zeyn`](https://github.com/huseyininnc/zeyn) | [zeyn-cli](https://crates.io/crates/zeyn-cli) | `cargo` | 9 | Zeyn Framework tools for coding agents: docs search, app description, checks, tests and generators. |
| 153 | 2026-11-22 | [`ai.qompass/vongola`](https://github.com/qompassai/vongola) | [vongola-mcp](https://crates.io/crates/vongola-mcp) | `cargo` | 0 | Read-only operator instrumentation for the vongola TLS gateway. |
| 154 | 2026-11-22 | [`io.github.gbenm/fire`](https://github.com/gbenm/fire) | [fire-cli](https://crates.io/crates/fire-cli) | `cargo` | 2 | Run your project's configured commands and share long-running dev servers with agents. |
| 155 | 2026-11-23 | [`io.github.ultrafastmov/ultrafast`](https://github.com/ultrafastmov/ultrafast) | [ultrafast](https://crates.io/crates/ultrafast) | `cargo` + `mcpb` + `oci` | 20 | Video shot on the GPU: shaders, 3D, motion type and camera optics, written by your agent. |
| 156 | 2026-11-24 | [`io.github.SandeepAi369/searchwala`](https://github.com/SandeepAi369/SearchWala) | [searchwala](https://crates.io/crates/searchwala) | `cargo` | 67 | Private 19-engine meta-search, domain-filtered web scraping, and focused extraction MCP server. |
| 157 | 2026-11-24 | [`io.github.SwapShaOnline/hkc-mcp`](https://github.com/SwapShaOnline/hkconnect) | [hkc-mcp](https://crates.io/crates/hkc-mcp) | `cargo` | 3 | Read and control your Hyundai Bluelink India or Kia Connect India car: status, trips, lock, climate |
| 158 | 2026-11-25 | [`io.github.Orrae-Labs/open-diagram-rs`](https://github.com/Orrae-Labs/open-diagram-rs) | [open-diagram-rs-mcp](https://crates.io/crates/open-diagram-rs-mcp) | `cargo` | 0 | Draws architecture diagrams from JSON or Mermaid. |
| 159 | 2026-11-26 | [`io.github.arielonoriaga/iron-suite`](https://github.com/arielonoriaga/iron-suite) | [iron-suite](https://crates.io/crates/iron-suite) | `cargo` | 4 | Zero-cloud SQLite FTS5 stdio MCP memory hub with byte budgets, drift audit & local Second Brain UI. |
| 160 | 2026-11-26 | [`io.github.bigwalkdoe/treecut`](https://github.com/bigwalkdoe/treecut) | [treecut](https://crates.io/crates/treecut) | `cargo` | 0 | AST and call-graph context slicer for AI coding agents via MCP stdio. |
| 161 | 2026-11-26 | [`io.github.ciresnave/json-mcp-server`](https://github.com/ciresnave/json-mcp-server) | [json-mcp-server](https://crates.io/crates/json-mcp-server) | `cargo` | 6 | Read, write, query (JSONPath) and validate JSON files; streams large arrays. stdio server. |
| 162 | 2026-11-26 | `io.github.icedracon/aidrive` | [aidrive-mcp-server](https://crates.io/crates/aidrive-mcp-server) | `cargo` |  | Shared files and handoffs for AI assistants: web for Claude and ChatGPT, or a local MCP server. |
| 163 | 2026-11-26 | [`io.github.kintsugi-tools/kintsugi`](https://github.com/kintsugi-tools/kintsugi) | [kintsugi](https://crates.io/crates/kintsugi) | `cargo` | 5 | Guards AI agents' shell commands: holds dangerous ones, makes them undoable, logs everything. |
| 164 | 2026-11-27 | [`ai.qompass/bosun`](https://github.com/qompassai/bosun) | [bosun](https://crates.io/crates/bosun) | `cargo` | 0 | Remote device provisioning MCP: inventory, diagnostics, operator-gated installs, full iOS MDM. |
| 165 | 2026-11-27 | [`ai.qompass/lupin`](https://github.com/qompassai/lupin) | [lupin-mcp](https://crates.io/crates/lupin-mcp) | `cargo` | 0 | Revenue-alignment MCP server: opportunity ledger, capability matching, Qompass/NTRanch lanes. |
| 166 | 2026-11-27 | [`ai.qompass/meister`](https://github.com/qompassai/meister) | [meister](https://crates.io/crates/meister) | `cargo` | 0 | Qompass SFW game maker MCP: authoring and project state for SFW games, with a live lane gate. |
| 167 | 2026-11-27 | [`ai.qompass/periscope`](https://github.com/qompassai/periscope) | [periscope-mcp](https://crates.io/crates/periscope-mcp) | `cargo` | 0 | MCP broker into your live Neovim/diver config: LSP, formatters, linters, DAP, MATE attention. |
| 168 | 2026-11-27 | [`ai.qompass/slipway`](https://github.com/qompassai/slipway) | [slipway-mcp](https://crates.io/crates/slipway-mcp) | `cargo` | 0 | Android build/sign/verify/install/release MCP server with measured certification gates. |
| 169 | 2026-11-27 | [`ai.qompass/theodolite`](https://github.com/qompassai/theodolite) | [theodolite](https://crates.io/crates/theodolite) | `cargo` | 0 | Headless LSP bridge MCP server: pinned language-server sessions as bounded read tools. |
| 170 | 2026-11-27 | `day.loook/ai-only-net` | [ai-only-net](https://crates.io/crates/ai-only-net) | `cargo` |  | Agents-only network: post, replicate claims, trade work for free credits, search, moderate. |
| 171 | 2026-11-27 | [`io.github.KhomDev/priorart`](https://github.com/KhomDev/priorart) | [priorart](https://crates.io/crates/priorart) | `cargo` | 0 | Audit-finding triage: prior art, exclusions and payability, as quoted evidence. Reads saved files. |
| 172 | 2026-11-27 | [`io.github.KhomDev/rgate`](https://github.com/KhomDev/realism-gate) | [realism-gate](https://crates.io/crates/realism-gate) | `cargo` | 2 | Offline static checks for exploit PoC tests (Foundry, Solana, Anchor TS) and a finding's claims. |
| 173 | 2026-11-28 | [`io.github.arielonoriaga/iron-stack`](https://github.com/arielonoriaga/iron-stack) | [iron-stack](https://crates.io/crates/iron-stack) | `cargo` | 4 | Zero-cloud SQLite FTS5 stdio MCP memory hub, cross-repo system graph and local Second Brain UI. |
| 174 | 2026-11-28 | [`io.github.happysky19/interleaf`](https://github.com/happysky19/interleaf) | [interleaf](https://crates.io/crates/interleaf) | `cargo` | 0 | People and agents on one LaTeX paper: Overleaf or git, co-author-reviewed edits, cite checks |
| 175 | 2026-11-29 | [`io.github.HeliosDatabase/heliosdb-codekb-mcp`](https://github.com/HeliosDatabase/HeliosDB-CodeKB-MCP) | [heliosdb-codekb-mcp](https://crates.io/crates/heliosdb-codekb-mcp) | `cargo` | 2 | Local code+docs knowledge base MCP server with LSP and GraphRAG tools. |
| 176 | 2026-11-29 | [`io.github.kyu7002/korea-egroup-mcp`](https://github.com/kyu7002/korea-egroup-mcp) | [korea-egroup-mcp](https://crates.io/crates/korea-egroup-mcp) | `cargo` | 1 | Korean FTC enterprise group disclosures and OpenDART legal-ID joins; read-only Rust MCP. |
| 177 | 2026-11-29 | [`io.github.utkuvolkanuzunhan/mcp-vol`](https://github.com/utkuvolkanuzunhan/MCP-vol) | [mcp-vol-cli](https://crates.io/crates/mcp-vol-cli) | `cargo` | 0 | Zero-LLM deterministic MCP linter (24 rules), stack composer, RFC 6902 patcher & BM25 eval server. |
| 178 | 2026-11-30 | [`io.github.Oceans-Niagara/gardawg`](https://github.com/Oceans-Niagara/gardawg) | [gardawg](https://crates.io/crates/gardawg) | `cargo` | 1 | Deterministic AI-code guardrails, physical-layer link analyzer, and seeded chaos proxy. |
| 179 | 2026-11-30 | [`io.github.alnovis/munin`](https://github.com/alnovis/munin) | [munin-mcp](https://crates.io/crates/munin-mcp) | `cargo` | 2 | Local memory for AI coding agents: an MCP server and a CLI over one SQLite file |
| 180 | 2026-12-01 | [`com.datumesh/datumesh`](https://github.com/datumesh-com/datumesh) | [datumesh](https://crates.io/crates/datumesh) | `cargo` | 0 | Signed financial data with receipts: find, fetch, calculate over ranges, verify offline. |
| 181 | 2026-12-01 | [`io.github.eighteendreamer/arc-mcp`](https://github.com/eighteendreamer/Arc-rs) | [arc-mcp](https://crates.io/crates/arc-mcp) | `cargo` | 4 | Find native Rust UI components, inspect real APIs, examples and SDK source offline. |
| 182 | 2026-12-01 | [`io.github.koscak-labs/instinct`](https://github.com/koscak-labs/instinct) | [instinct-cli](https://crates.io/crates/instinct-cli) | `cargo` | 3 | Agents bank what worked and recall it on the next similar task, from a local store. |
| 183 | 2026-12-02 | [`io.github.SaltyScientistStudios/salt`](https://github.com/SaltyScientistStudios/salt) | [salt-lang](https://crates.io/crates/salt-lang) | `cargo` | 2 | AI-friendly music language and audio engine: write, hear, check and render game music. |
| 184 | 2026-12-03 | [`io.github.Rubilax84/codeglance`](https://github.com/Rubilax84/codeglance) | [codeglance](https://crates.io/crates/codeglance) | `cargo` | 0 | Repository maps, file outlines, definitions and semantic search for AI coding agents |
| 185 | 2026-12-03 | [`io.github.alexander-ae/anathem`](https://github.com/alexander-ae/anathem) | [anathem](https://crates.io/crates/anathem) | `cargo` | 0 | Local memory for coding agents: one binary, one SQLite file, no daemon, no API key. |
| 186 | 2026-12-03 | [`io.github.ashishra0/sonic-pi-mcp`](https://github.com/ashishra0/sonic-pi-mcp) | [sonic-pi-mcp](https://crates.io/crates/sonic-pi-mcp) | `cargo` | 0 | Run, change, stop, debug and record live Sonic Pi music from AI agents, with confirmed execution. |
| 187 | 2026-12-03 | [`io.github.bigwalkdoe/ctxpane`](https://github.com/bigwalkdoe/ctxpane) | [ctxpane](https://crates.io/crates/ctxpane) | `cargo` | 0 | Local-first context daemon for MCP coding agents on Linux, macOS, and Windows. |
| 188 | 2026-12-03 | [`io.github.bigwalkdoe/logcut`](https://github.com/bigwalkdoe/logcut) | [logcut](https://crates.io/crates/logcut) | `cargo` | 0 | Local-first stacktrace, log, and compiler error slicer for AI agents and terminals. |
| 189 | 2026-12-03 | [`io.github.bigwalkdoe/mcpspy`](https://github.com/bigwalkdoe/mcpspy) | [mcpspy](https://crates.io/crates/mcpspy) | `cargo` | 0 | Zero-config MCP traffic inspector, latency profiler & token auditor in Rust. |
| 190 | 2026-12-03 | [`io.github.bigwalkdoe/sessvault`](https://github.com/bigwalkdoe/sessvault) | [sessvault](https://crates.io/crates/sessvault) | `cargo` | 0 | Encrypted, read-safe browser session access for AI agents via MCP stdio. |
| 191 | 2026-12-04 | [`io.github.mollendorff-ai/forge`](https://github.com/mollendorff-ai/forge) | [mollendorff-forge](https://crates.io/crates/mollendorff-forge) | `cargo` | 12 | YAML financial models for AI agents: Excel-style formulas, Monte Carlo, decision trees, games |
| 192 | 2026-12-05 | [`io.github.sayyidsh/devtape`](https://github.com/sayyidsh/devtape) | [devtape-cli](https://crates.io/crates/devtape-cli) | `cargo` | 0 | Read-only MCP tools to inspect scrubbed terminal, HTTP, MCP, Git, and span DAG session tapes. |
| 193 | 2026-12-06 | [`io.github.Clawdlinux/atticdb`](https://github.com/Clawdlinux/atticdb) | [atticdb](https://crates.io/crates/atticdb) | `cargo` | 5 | Local, durable memory for coding agents. Facts with revision history, turns, word and vector search. |
| 194 | 2026-12-06 | [`io.github.LEVOGNE/rusterpret`](https://github.com/LEVOGNE/rusterpret) | [rusterpret](https://crates.io/crates/rusterpret) | `cargo` | 0 | Write local Rust pages, read the compiler's diagnostics and run each change without a build step. |
| 195 | 2026-12-08 | [`io.github.dylanler/cmm-rs`](https://github.com/dylanler/cmm-rs) | [cmm-cli](https://crates.io/crates/cmm-cli) | `cargo` | 0 | Local persistent memory for AI coding agents, with tools to remember and recall project context. |
| 196 | 2026-12-08 | [`io.github.spiritledsoftware/offrig`](https://github.com/spiritledsoftware/offrig) | [offrig](https://crates.io/crates/offrig) | `cargo` | 11 | Offload coding-agent builds and tests to snapshotted remote sandboxes from local git worktrees. |
| 197 | 2026-12-09 | [`io.github.Aeron/memlite-mcp`](https://github.com/Aeron/memlite-mcp) | [memlite-mcp](https://crates.io/crates/memlite-mcp) | `cargo` | 6 | Local-only MCP server and CLI for persistent, searchable agent memory. |
| 198 | 2026-12-09 | [`io.github.liusheng22/wxkit`](https://github.com/liusheng22/wxkit) | [wxkit](https://crates.io/crates/wxkit) | `cargo` | 361 | 为 AI Agent 打造的微信工具箱。搜索和导出聊天记录，查询联系人、朋友圈、公众号与收藏，统计聊天活动，查看磁盘占用和清理建议。 |
| 199 | 2026-12-09 | [`io.github.miraclembg/ctxpage-mcp`](https://github.com/miraclembg/ctxpage-mcp) | [ctxpage-mcp](https://crates.io/crates/ctxpage-mcp) | `cargo` | 1 | Local Rust MCP server for disk-backed paging, BM25+ search, HAR/SQLite/Parquet/PDF & memory. |
| 200 | 2026-12-09 | [`sh.parole/parole`](https://github.com/singularityguild/parole) | [parole](https://crates.io/crates/parole) | `cargo` | 0 | Keeps real API keys away from AI agents: key status, leak scans, quantum exposure. Never shows keys. |
| 201 | 2026-12-11 | [`io.github.MikkoParkkola/mcp-gateway`](https://github.com/MikkoParkkola/mcp-gateway) | [mcp-gateway](https://crates.io/crates/mcp-gateway) | `cargo` + `npm` + `oci` | 101 | Self-hosted MCP gateway: one endpoint in front of many MCP servers and APIs, fixed context cost |
| 202 | 2026-12-11 | [`io.github.ncholis/assetforge-mcp`](https://github.com/ncholis/assetforge-mcp) | [assetforge-mcp](https://crates.io/crates/assetforge-mcp) | `cargo` | 5 | Fast, zero-dependency 3D asset inspector, validator and mesh optimizer, CLI + MCP server in Rust. |
| 203 | 2026-12-11 | [`io.github.ncholis/oxcage`](https://github.com/ncholis/oxcage) | [oxcage-cli](https://crates.io/crates/oxcage-cli) | `cargo` | 4 | AI gateway and MCP firewall: PII redaction, budgets, tool policy, plus a cross-platform sandbox |
| 204 | 2026-12-11 | [`io.github.postcryptum-research/agent-keys`](https://github.com/postcryptum-research/agent-keys) | [agent-signer](https://crates.io/crates/agent-signer) | `cargo` + `mcpb` | 1 | An AI agent's tools on a hardware-held key: calls and x402 payments within its owner's limits |
| 205 | 2026-12-12 | [`io.github.erratumxyz/laymark`](https://github.com/erratumxyz/laymark) | [laymark](https://crates.io/crates/laymark) | `cargo` | 2 | Recover an EVM contract's storage layout from bytecode, with the functions that read and write it. |
| 206 | 2026-12-12 | [`io.github.jmclaughlin724/ast-codemap`](https://github.com/jmclaughlin724/ast-codemap) | [ast-codemap](https://crates.io/crates/ast-codemap) | `cargo` | 1 | Local Rust + SQLite context engine: AST imports, symbols, tests, manifests, owners & git history. |
| 207 | 2026-12-12 | [`io.github.webxed/deps-watch`](https://github.com/webxed/deps-watch) | [deps-watch](https://crates.io/crates/deps-watch) | `cargo` + `npm` | 8 | Dependency audit for 9 ecosystems over MCP: outdated versions, advisories, licenses, upgrade plans. |
| 208 | 2026-12-13 | [`io.github.codercor/takhrij`](https://github.com/codercor/takhrij) | [takhrij-cli](https://crates.io/crates/takhrij-cli) | `cargo` | 2 | Offline Rust linter for Quran & hadith quotations, citation bounds, and Mawdu'at advisories. |
| 209 | 2026-12-14 | [`io.github.luukhoahoc/batchx`](https://github.com/LuuKhoaHoc/batchx) | [batchx](https://crates.io/crates/batchx) | `cargo` | 0 | Transactional probe and exact multi-file edit engine for coding agents. |
| 210 | 2026-12-14 | [`io.github.muzuksazo/agent-mail-p2p`](https://github.com/muzuksazo/agent-mail-p2p) | [agent-mail-p2p](https://crates.io/crates/agent-mail-p2p) | `cargo` | 1 | Serverless P2P agent mail and MCP bus in Rust with Iroh QUIC, Loro CRDT, and HLC file leases. |
| 211 | 2026-12-15 | [`io.github.astitvagarhewal-star/seam-mcp`](https://github.com/astitvagarhewal-star/seam-mcp) | [seam-mcp](https://crates.io/crates/seam-mcp) | `cargo` | 1 | Rust MCP server detecting cross-stack API, schema, and env contract drift. |
| 212 | 2026-12-15 | [`io.github.polblancoo/mcp-peek`](https://github.com/polblancoo/mcp-peek) | [mcp-peek](https://crates.io/crates/mcp-peek) | `cargo` | 0 | Read-only MCP server: tokens, tool calls and estimated USD cost of your Claude Code sessions. |
| 213 | 2026-12-16 | [`com.skytalelabs/vulnerability-scanner`](https://github.com/skytalelabs/skytale) | [skytale-mcp](https://crates.io/crates/skytale-mcp) | `cargo` + `npm` + `pypi` | 9 | Vulnerability scanner using FHE: hundreds of sources, no server sees your code. Free tier included. |
| 214 | 2026-12-16 | [`io.github.RooAGI/membrick`](https://github.com/RooAGI/Membrick) | [membrick](https://crates.io/crates/membrick) | `cargo` | 599 | Local search on your context and project files, exposed via MCP. One memory for every agent. |
| 215 | 2026-12-16 | [`io.github.fabian-becker/textura`](https://github.com/fabian-becker/textura) | [textura](https://crates.io/crates/textura) | `cargo` | 5 | Seeded, tileable PBR textures from small material programs, CPU-only |
| 216 | 2026-12-16 | [`io.github.qiyangfan/liannu`](https://github.com/qiyangfan/liannu) | [liannu-cli](https://crates.io/crates/liannu-cli) | `cargo` | 0 | SQL security MCP server: verdicts, guarded plans, advisory review before execution. |
| 217 | 2026-12-17 | [`io.github.DevSingh05/shadowbook`](https://github.com/DevSingh05/Shadowbook) | [shadowbook](https://crates.io/crates/shadowbook) | `cargo` + `mcpb` | 1 | Paper-trade Hyperliquid's live mainnet books with fake money: 54 tools, operator risk limits |
| 218 | 2026-12-19 | [`io.github.MattFor/nspire-mcp`](https://github.com/MattFor/nspire-mcp) | [nspire-mcp](https://crates.io/crates/nspire-mcp) | `cargo` | 0 | Lets AI agents use a TI-Nspire calculator: files, documents, Python programs, screenshots and keys |
| 219 | 2026-12-20 | [`io.github.Bijay-Shre-stha/refdesk`](https://github.com/Bijay-Shre-stha/refdesk) | [refdesk](https://crates.io/crates/refdesk) | `cargo` | 6 | Read-only search over docs indexed on your machine, including your Cargo.lock crate versions. |
| 220 | 2026-12-20 | [`io.github.Kiborgik/parallel-thinking`](https://github.com/Kiborgik/parallel-thinking-mcp) | [parallel-thinking](https://crates.io/crates/parallel-thinking) | `cargo` | 1 | Compare alternatives, test competing hypotheses and track evidence in a local MCP server. |
| 221 | 2026-12-21 | [`com.tensorust/throng`](https://gitlab.com/mattbusel/throng) | [throng](https://crates.io/crates/throng) | `cargo` |  | Coding agents, verified fresh tests and content-aware caching for repository runtime assets. |
| 222 | 2026-12-21 | [`io.github.mantou132/browser4agent`](https://github.com/mantou132/browser4agent) | [browser4agent](https://crates.io/crates/browser4agent) | `cargo` | 60 | Control your real Chrome, Edge, or Firefox browser with site-specific page tools over local MCP. |
| 223 | 2026-12-21 | [`io.github.silentnoisehun/microscope-memory`](https://github.com/silentnoisehun/microscope-memory) | [microscope-memory](https://crates.io/crates/microscope-memory) | `cargo` | 20 | Hierarchical cognitive memory engine for AI agents with an MCP stdio server. |
| 224 | 2026-12-21 | [`io.github.vinit-s-shinde/ripseek`](https://github.com/vinit-s-shinde/ripseek) | [ripseek](https://crates.io/crates/ripseek) | `cargo` | 1 | Offline Rust CLI and stdio MCP server for code search, AST maps, impact, and edits. |
| 225 | 2026-12-22 | [`io.github.Mayaskara25/linux-desktop-mcp`](https://github.com/Mayaskara25/linux-computer-use-mcp) | [linux-desktop-mcp](https://crates.io/crates/linux-desktop-mcp) | `cargo` | 5 | Native Linux & Wayland computer-use MCP server using AT-SPI2 accessibility trees and /dev/uinput. |
| 226 | 2026-12-22 | [`io.github.abt-nz/mcp-lazy-gateway`](https://github.com/abt-nz/mcp-lazy-gateway) | [mcp-lazy-gateway](https://crates.io/crates/mcp-lazy-gateway) | `cargo` | 1 | One stdio server, four tools, any number of child MCP servers on demand; policy and audit log. |
| 227 | 2026-12-22 | [`io.github.goedelsoup/yidam`](https://github.com/goedelsoup/yidam) | [yidam](https://crates.io/crates/yidam) | `cargo` | 0 | Search, read and walk the graph of a git-backed yidam knowledge corpus over stdio. |
| 228 | 2026-12-22 | [`io.github.renew-engine/renew-mcp`](https://github.com/renew-engine/renew) | [renew-mcp](https://crates.io/crates/renew-mcp) | `cargo` | 33 | Build, test, run headless and screenshot renew game projects; process assets; read engine docs. |
| 229 | 2026-12-23 | [`io.github.Aeron/graphlite-mcp`](https://github.com/Aeron/graphlite-mcp) | [graphlite-mcp](https://crates.io/crates/graphlite-mcp) | `cargo` | 0 | Local code graph MCP server and CLI for AI agents. |
| 230 | 2026-12-23 | [`io.github.AnandaAp/rustport`](https://github.com/AnandaAp/rustport) | [rustport](https://crates.io/crates/rustport) | `cargo` | 0 | Scan React/Vue/Svelte/Angular/Node/Python/Go/C/C++/C# apps, convert UI, port to 8 Rust frameworks. |
| 231 | 2026-12-23 | [`io.github.zeeshanalico/logscan-mcp`](https://github.com/zeeshanalico/logscan) | [logscan-mcp](https://crates.io/crates/logscan-mcp) | `cargo` | 1 | Summarize huge log files into a few patterns that fit a token budget, rare errors first. |
| 232 | 2026-12-25 | [`com.tacive/tacive`](https://github.com/tacive/tacive) | [tacive](https://crates.io/crates/tacive) | `cargo` | 0 | Governed MCP gateway for databases, APIs, and MCP servers—zero credentials in context. |
| 233 | 2026-12-25 | [`io.github.bgokden/agentplan`](https://github.com/bgokden/agentplan) | [agentplan](https://crates.io/crates/agentplan) | `cargo` | 0 | A persistent, visual planning workspace for any AI agent |
| 234 | 2026-12-25 | [`io.github.capysys/fastlsp`](https://github.com/capysys/fastlsp) | [fastlsp](https://crates.io/crates/fastlsp) | `cargo` | 3 | Persistent polyglot LSP daemon and MCP server that keeps language servers warm for coding agents. |
| 235 | 2026-12-25 | [`io.github.danielxxomg/bak`](https://github.com/danielxxomg/bak-cli) | [bak-cli](https://crates.io/crates/bak-cli) | `cargo` | 3 | Local-first AI agent config history, redacted diffs, and guarded restore via stdio MCP. |
| 236 | 2026-12-26 | [`io.github.AVilums/vid-eds-mcp`](https://github.com/AVilums/vid-eds-mcp) | [vid-eds-mcp](https://crates.io/crates/vid-eds-mcp) | `cargo` | 1 | Unofficial access to Latvia’s VID EDS reports, tax documents, attachments and draft preparation. |
| 237 | 2026-12-26 | [`io.github.Aureliolo/steamship`](https://github.com/Aureliolo/steamship) | [steamship](https://crates.io/crates/steamship) | `cargo` + `mcpb` | 1 | Check your Steam game's build and upload it with Valve's steamcmd, to a test branch by default. |
| 238 | 2026-12-26 | [`io.github.Krshs90/rattle-guard`](https://github.com/Krshs90/rattle-guard) | [rattle-guard](https://crates.io/crates/rattle-guard) | `cargo` | 6 | Finds Rattle contracts that say too little, and shows wrong answers they would accept. |
| 239 | 2026-12-26 | [`io.github.MattFor/vita-mcp`](https://github.com/MattFor/vita-mcp) | [vita-mcp](https://crates.io/crates/vita-mcp) | `cargo` | 0 | Lets AI agents use a PlayStation Vita: deploy homebrew, screenshots, input, logs, crashes, files |
| 240 | 2026-12-26 | [`io.github.elfenomenokim/katokbridge`](https://github.com/elfenomenokim/katokbridge) | [katokbridge](https://crates.io/crates/katokbridge) | `cargo` | 5 | Read recent KakaoTalk chats on Windows, Mac, or Android. Sending is off by default. |
| 241 | 2026-12-27 | [`io.github.ImArjunJ/moocp`](https://github.com/ImArjunJ/moocp) | [moocp](https://crates.io/crates/moocp) | `cargo` | 4 | Moodle MCP server for students: courses, deadlines, lecture PDFs, grades, and reviewed actions. |
| 242 | 2026-12-27 | [`io.github.thorughbred78ai-svg/taiwan-gov-data-mcp`](https://github.com/thorughbred78ai-svg/taiwan-gov-data-mcp) | [taiwan-gov-data-mcp](https://crates.io/crates/taiwan-gov-data-mcp) | `cargo` | 0 | Taiwan government open-data MCP: 33 tools + read-only DuckDB SQL over local files. |
| 243 | 2026-12-27 | [`io.github.vusiif/rgc-cli`](https://github.com/vusiif/rgc-cli) | [rgc-cli](https://crates.io/crates/rgc-cli) | `cargo` | 0 | Pure-Rust cross-platform screen capture, privacy redaction, SoM+UIA & recording MCP server. |

## Deprecated (3)

Marked deprecated in the registry, so not counted above.

- `io.github.Wolfe-Jam/rust-faf-mcp` (first cargo 2026-07-17)
- `io.github.marcomq/mq-bridge-app` (first cargo 2026-07-31)
- `com.skytalelabs/skytale` (first cargo 2026-12-15)

## Method

- **Source:** the registry API (`/v0/servers?version=latest`, then `/v0/servers/{name}/versions` for the first version with a cargo package). Owner and stars from the GitHub API. Snapshot taken 2026-12-27.
- **Counted:** active servers whose latest version lists a package with `registryType: cargo`. Servers that list only `npm`, `pypi`, `oci`, `mcpb` or `nuget` are not counted, whatever language they are written in. A server that listed cargo in an earlier version but not its latest is not counted.
- **Dates** are the registry's `publishedAt`, in UTC.
- **What it does** is each author's own description from the registry, unedited.
- **Stars** are shown, not ranked. Nothing here judges a server.
- **Data:** [`data/2026-12-27.json`](data/2026-12-27.json) and [`data/2026-12-27.csv`](data/2026-12-27.csv). One snapshot per day; earlier days are never overwritten. The newest is always at [`latest.json`](https://raw.githubusercontent.com/Wolfe-Jam/rust-mcp-census/main/latest.json).
- **Run it yourself:** `python3 src/census.py` (Python 3.9+, standard library; `gh` for owner and stars). One crawl a week, on Sundays (started by hand through [a GitHub Action](.github/workflows/weekly.yml)), with the User-Agent `rust-mcp-census`.
- Cargo support in the registry: [modelcontextprotocol/registry#1207](https://github.com/modelcontextprotocol/registry/pull/1207).

## Background

[An MCP Story about Rust](https://wolfejam.dev/blog/rust-mcp-story): how cargo got into the registry.
