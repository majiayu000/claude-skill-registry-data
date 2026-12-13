---
name: github-gem-seeker
description: "Use when a problem is universal enough that open-source developers have likely solved it already—format conversion, media handling, scraping, archiving, automation, CLI utilities, or niche libraries—before writing custom code from scratch"
---

# GitHub Gem Seeker

Search GitHub for battle-tested, maintained open-source repositories, CLI tools, and libraries instead of reinventing the wheel. **Do not write custom code for a solved problem until you have checked whether a clean, active GitHub gem already exists.**

## The Prime Directive

```
SEARCH GITHUB FOR PROVEN GEMS BEFORE WRITING CUSTOM CODE
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task involves a general-purpose problem (media/format conversion, scraping, archiving, parsing, CLI tooling, secret scanning, diffing, or automation) where open-source solutions likely exist.
- Before building a custom utility script, wrapper, or parser that will take more than a few lines of glue.
- When the user asks for the best open-source tool, library, or "GitHub gem" for a job.

**Skip:**
- Domain-specific business logic, proprietary workflows, or glue code that only connects your existing modules.
- When the project already has an approved dependency or internal helper for the task (`godmode:codebase-conventions`).
- Architectural system design or API/schema design (`godmode:reference-first` covers published specs and architectures).

## The Protocol

1. **Pin the need in one sentence.**
   State the exact capability required, the target runtime/stack (for example Python 3.12, Rust single binary, Node 20, ARM64 Linux), and hard constraints (license, offline use, memory ceiling, no daemon).

2. **Search GitHub from three angles.**
   Run targeted web searches or GitHub API queries (`gh search repos` if authenticated):
   - Functional query: `site:github.com <capability> <language or CLI>`
   - Category terms: repo naming patterns (`cli`, `toolkit`, `parser`, `exporter`, `-rs`, `-py`)
   - Curated comparisons: `"awesome <topic>"` or `"alternatives to <known tool>"`

3. **Shortlist 5 to 8 candidates.**
   Record for each candidate: repo `owner/name`, license, primary language, install method (`pip`, `npm`, `cargo`, `apt`, binary release), and what it actually accepts and outputs.

4. **Screen against live maintenance and security signals.**
   Verify against live repository metadata (not memory or stale blog posts):
   - **Activity:** commits or releases within the last 6–12 months, or clear stability if feature-complete.
   - **Maintainer health:** issues/PRs triaged, no unresolved critical security or data-loss bugs on the front page.
   - **License fit:** permissive or compatible with the target project (MIT, Apache-2.0, BSD-2/3, ISC; flag GPL/AGPL when incompatible).
   - **Platform & footprint fit:** check ARM64/Linux compatibility, binary size, and runtime dependencies (`godmode:environment-awareness`).
   - **Supply-chain hygiene:** check for suspicious install scripts, unpinned curl-pipe-bash installers, or unmaintained transitive trees (`godmode:security-protocol`).

5. **Deliver a decision-ready verdict.**
   Present:
   - **Primary pick:** `owner/name` — why it fits, exact install/run command, and its concrete catches or limitations.
   - **Fallback pick:** `owner/name` — when to prefer it over the primary.
   - **Rejected candidates:** name 2–3 contenders and the specific reason each was ruled out (stale, wrong license, heavy runtime, missing feature).
   - **Verdict:** choose one of **Adopt**, **Adopt with wrapper**, or **Build custom (borrowing patterns from nearest repo)**, and state the E0/E2 verification tier of the facts you cited.

## Search Query Patterns

Use specific, multi-angle queries so you do not miss focused, low-marketing tools:

- **Capability + runtime:** `site:github.com "<capability>" ("rust" OR "go" OR "python") cli`
- **Alternative hunting:** `"alternatives to <heavy tool>" github` or `"lightweight <category>" site:github.com`
- **Awesome lists:** `"awesome-<domain>" site:github.com` to discover established category leaders fast
- **GitHub CLI (when `gh` is authenticated):** `gh search repos "<keywords>" --sort stars --limit 10`

## Recommendation Output Template

```markdown
### Need
<One-sentence need + target runtime/OS/license constraints>

### Primary Pick: <owner/name> (<license>)
- **Why it fits:** <concrete match to I/O and constraints>
- **Install / Run:** `<exact command>`
- **Catches:** <limits, edge cases, or dependencies>

### Fallback Pick: <owner/name> (<license>)
- **When to use instead:** <specific scenario>

### Rejected Candidates
- `<owner/name>`: <reason rejected>
- `<owner/name>`: <reason rejected>

### Verdict
<Adopt | Adopt with wrapper | Build custom from nearest repo> (Tier: E0/E2)
```

## Evaluation Rubric

| Signal | Green | Yellow (probe further) | Red (reject unless no alternative) |
|---|---|---|---|
| Last commit / release | ≤ 6 months | 6–18 months (check if feature-complete) | > 24 months with unmerged bug PRs |
| License | MIT / Apache-2.0 / BSD | LGPL / MPL-2.0 | Missing license or incompatible copyleft |
| Install & runtime | Single binary or clean package | Needs build toolchain | `curl \| sh` only, or broken build |
| Docs & examples | Clear README, I/O examples, CLI `--help` | Sparse README, tests clarify usage | No usage docs or broken examples |
| Platform fit | Verified on target OS/arch | Needs minor flag or wrapper | Requires unavailable daemon (e.g. Docker) |

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "It is faster to just write 50 lines myself" | 50 lines of custom parser or converter becomes 500 lines of edge-case bugs; a 5-minute search finds battle-tested code. |
| "I already know the most popular repo for this" | Popularity from memory may be stale or deprecated; check live repo status and newer focused gems. |
| "High star count means it is safe and maintained" | Many high-star repos are archived or unmaintained; inspect recent commits, open issues, and release cadence. |
| "I will just install the first result" | The first result may have an incompatible license, missing ARM64 binaries, or heavy runtime dependencies. |
| "I can recommend it without checking the README or license" | Unchecked recommendations are E4 guesses; verify license, install path, and I/O constraints from primary sources. |
| "One candidate is enough" | Without a fallback and explicit rejections, you cannot tell if the pick was evaluated or just grabbed first. |

## Guardrails

**Never:**
- Recommend a repository from memory without verifying its current existence, license, and maintenance state.
- Claim a tool works on the target platform without checking its architecture/runtime requirements.
- Skip naming rejected alternatives or concrete catches on the primary pick.
- Suggest `curl | sh` or unverified third-party binaries without flagging the supply-chain risk.

**Always:**
- Pin constraints (stack, OS/arch, license, memory/daemon limits) before searching.
- Check at least 5 candidates when available before picking primary and fallback.
- Cite the repository URL and verification tier (E0 if installed and tested locally, E2 if read from primary repo/docs).
- Hand off to `godmode:security-protocol` before adding any new dependency to a project.

## Connections

- `godmode:reference-first`: architectural and design-pattern lookup before designing systems.
- `godmode:grounding`: live verification of versions, flags, licenses, and repository metadata.
- `godmode:environment-awareness`: OS, architecture, and runtime constraint checks.
- `godmode:security-protocol`: dependency and supply-chain vetting before adoption.
- `search-first`: broader codebase and tool search before writing custom code.
