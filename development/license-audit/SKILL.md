---
name: license-audit
description: Checks whether anything a project or library depends on (GPL, AGPL, LGPL, unknown terms) conflicts with how it ships or with its own permissive terms, then writes an SBOM and NOTICE. Use when asked if our dependencies are safe to use commercially.
---

# License Audit

"Can we ship this?" List the license of every installed dependency, direct and transitive, then flag the ones that clash with how the code reaches people. A GPL library in a SaaS backend is usually fine. The same library in a desktop app is not. An AGPL library in a SaaS backend is a problem. The model decides, so get the model right first.

This is not legal advice, and every report must say so. The skill reads metadata and license text, and both can be wrong.

## 1. Pin the distribution model

| `--model` | Means | Usually a problem |
|---|---|---|
| `saas` | runs on your servers, users reach it over a network | AGPL/SSPL, non-commercial or source-available |
| `distributed` | you hand out binaries, apps, containers, on-prem installs, or a browser bundle | GPL, AGPL, LGPL when statically linked or bundled |
| `library` | you publish a package others build on | GPL/AGPL (your users inherit them) |
| `internal` | only your own staff use it | non-commercial terms; little else |

Without `--model`, the script infers one per project and prints why: a server framework means `saas`, Electron, Expo or Capacitor means `distributed`, a frontend framework means `distributed` (the bundle goes to every browser), a non-private package with `main`/`exports` means `library`. When nothing matches it assumes `distributed` and says "assumed". If a reason says "assumed", or the repo mixes a server and an app, ask the user how it ships and rerun with `--model`. Do not ask the question back as a prompt from the script; it never reads stdin.

## 2. Run the script

```bash
python3 scripts/license_audit.py                          # current folder, model inferred
python3 scripts/license_audit.py path/to/repo --model saas
python3 scripts/license_audit.py --prod-only --md         # markdown table, dev tools left out
python3 scripts/license_audit.py --csv > sbom.csv         # SBOM-style list: name, version, license, source, scope, path
python3 scripts/license_audit.py --json                   # everything, for follow-ups
python3 scripts/license_audit.py --notice NOTICE.md       # attribution file for production dependencies
python3 scripts/license_audit.py --fail-on high           # CI gate: exit 1 on a high finding
python3 scripts/license_audit.py --svg card.svg [--square] [--theme light] [--no-credit]
```

Offline and read-only. It installs nothing and calls no registry. It walks the folder up to 5 levels deep (node_modules, .git, venvs, vendor and build output skipped) and audits every install root it finds. A package found in several projects is reported once: the installed copy, the production one and the worst severity win.

- **npm:** every `node_modules/**/package.json`, pnpm's `.pnpm` store included. It reads the `license` SPDX expression, the deprecated `license` object and `licenses` array, and `SEE LICENSE IN <file>`. Without node_modules it falls back to the `license` fields in package-lock.json v2/v3. pnpm-lock.yaml and yarn.lock give only the dependency set, so those packages show as "not installed".
- **Python:** each virtualenv (any folder holding `pyvenv.cfg`), `*.dist-info/METADATA`. It reads `License-Expression` first, then a short `License`, then whole license text pasted into `License`, then `License ::` classifiers, then the license files. Prod vs dev comes from requirements*.txt and pyproject.toml.
- **Go:** go.mod requires (direct vs `// indirect`), vendor/modules.txt, and LICENSE text from vendor/ or the module cache (`$GOMODCACHE`, `$GOPATH/pkg/mod`). Local `replace` targets are skipped. It reads go.sum only for go.mod files older than Go 1.17.
- **Cargo:** Cargo.lock, plus the `license` / `license-file` fields in `$CARGO_HOME/registry/src/*/<crate>-<version>/Cargo.toml`.
- **Last resort, every ecosystem:** LICENSE/COPYING text, then the README, matched against built-in phrase fingerprints (MIT, BSD-2/3/4, Apache-2.0, ISC, 0BSD, MPL-2.0, LGPL-2.0/2.1/3.0, GPL-2/3, AGPL-3, SSPL, BUSL, Elastic, Commons Clause, CC-BY-NC, Unlicense, CC0, Zlib, BSL-1.0, PSF). The `source` column says which one was used. Several different license files in one package are read as AND (a vendored component's license applies too), and so are several license classifiers; only declared metadata can say OR.

How expressions are read: WITH binds tighter than AND, and AND tighter than OR. `OR` keeps the most permissive choice, because the licensee picks. `AND` keeps the strictest, because all of them apply. Relaxing exceptions (`Classpath-exception-2.0`, `GCC-exception-3.1`, `LLVM-exception` and similar) move a copyleft license one step lighter. `WITH Commons-Clause` makes it restricted. The SPDX spec says operators are case-sensitive, but the script also accepts lowercase `and`/`or` because real metadata uses them. Free-text spellings seen in the wild (`Apache 2`, `GPLv2 or later`, `MIT/X11`, the legacy `MIT/Apache-2.0`) are mapped to SPDX ids.

Two traps: npm `UNLICENSED` means no rights granted (proprietary), not the Unlicense. `BSL-1.0` is the permissive Boost license, and the Business Source License is `BUSL-1.1`.

| Category | Examples |
|---|---|
| permissive | MIT, BSD, Apache-2.0, ISC, Unlicense, CC0, BSL-1.0, PSF-2.0 |
| weak copyleft | LGPL, MPL, EPL, CDDL, OFL, CC-BY-SA |
| strong copyleft | GPL-2.0, GPL-3.0, EUPL |
| network copyleft | AGPL-3.0, SSPL-1.0, OSL-3.0 |
| restricted | BUSL-1.1, Elastic-2.0, Commons Clause, CC-BY-NC, PolyForm Noncommercial, UNLICENSED |
| unknown | missing, unreadable, custom text, not installed |

Severity for a production dependency:

| | saas | distributed | library | internal |
|---|---|---|---|---|
| weak copyleft | info | low (LGPL: medium) | low | info |
| strong copyleft | low | high | high | info |
| network copyleft | high | high | high | low |
| restricted | high | high | high | medium |
| unknown | medium | medium | medium | low |

Dev-only dependencies drop a step: high and medium become low, low becomes info. A restricted license stays medium, because non-commercial terms cover using a tool, not only shipping it. Separate checks compare the project's own license with what it ships. A MIT or other permissive project that depends on GPL or AGPL code gets high as a library and medium when distributed. A GPL-2.0-only project that depends on Apache-2.0 code gets medium, because the FSF calls those incompatible.

Exit codes: `0` done · `1` a finding at or above `--fail-on` · `2` bad path, nothing installed or locked, or an output file could not be written. On `2` with "nothing installed", ask the user to install dependencies (npm ci, a venv, `go mod download`, `cargo fetch`) and rerun. Do not install anything yourself without a yes.

## 3. Check before you report

1. **Every unknown:** open the package's LICENSE, README or repository and read it. A `SEE LICENSE IN` package with custom text is often a commercial license; quote its first lines. A "not installed" group means installing first, not guessing.
2. **Every high and medium copyleft:** open its license file and confirm the declared license matches the text. Metadata goes stale; one package can declare LGPL and ship a GPL text for a bundled tool. Check where it sits: a CLI only run at build time is not linked into your product, and a separately run service is not the same as a linked library.
3. **The path:** "pulled in by" is the shortest chain from a direct dependency. Swapping or removing that direct dependency is the usual fix. An empty path means no manifest named any direct dependency, or the package is orphaned. Go shows `(indirect)`; run `go mod why -m <module>` for the chain.
4. **The model:** redo step 1 if what you learned changes how it ships.

## 4. Report

```markdown
## License audit: <project>  (not legal advice)
212 deps (180 prod, 32 dev) · 3 copyleft · 1 unknown · model: saas (server framework: express) · own license: MIT

| Severity | Package | License | Scope | Pulled in by | Why | Fix |
|---|---|---|---|---|---|---|
| high | ghostdb@2.1.0 | AGPL-3.0-only | prod | orm > ghostdb | network use triggers source sharing | swap for X, or run it as a separate unmodified service |
| medium | widget@0.3.0 | unknown | prod | widget | no license file: all rights reserved | ask the maintainer, or replace |
```

Then the fixes, worst first: replace, isolate (separate process, separate service, dynamic linking), buy a commercial license, or change your own license. Offer `--notice NOTICE.md` when the project ships anything; Apache-2.0 asks for upstream NOTICE files to be passed on, and the generator includes them. Offer `--csv` when someone asks for an SBOM; say it is SBOM-style, not SPDX or CycloneDX. End with the disclaimer line.

If a card was written, give its path. It shows counts and license ids only, never package paths or the project name.

## Blind spots

- Metadata is the author's claim. Text fingerprints are keyword checks, not a full license matcher. Read the file before calling anything a violation.
- A license file that holds several licenses is read as the first one found. Bundled third-party code inside a package (vendored C libraries, fonts, data files) is not seen.
- Only installed or locked packages are read. Optional platform packages that were not installed on this machine are missing. Test-only Go modules are not told apart from build ones.
- The graph is by package name, so two versions of one package share their edges.
- A SaaS frontend bundle is still distributed to browsers: judge frontend projects as `distributed` even when the backend is `saas`.
- Static vs dynamic linking, file-level MPL obligations and "aggregate" vs "combined work" questions need a human. The script only flags them.
- Fonts, images, datasets and models have licenses too, and those files usually lack package metadata.

## Not this skill

Typosquats and malicious install scripts before an install belong to package-vetter. CVEs, outdated and unused packages belong to dependency-doctor. The size or cost of adding one package belongs to dependency-weigh-in. Your own README's license section, badge and LICENSE-vs-README check belong to readme-glow-up.

## Do not

- Call anything legal, compliant or safe. Say "no findings for this model" and repeat the disclaimer.
- Change dependencies, lockfiles or the project's license without the user's go-ahead.
- Put private package names or paths on a card meant for posting.
