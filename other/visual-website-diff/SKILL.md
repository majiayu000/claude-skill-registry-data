---
name: visual-website-diff
description: Compare two versions of a website page by page and show every change on the live new site — a yellow highlight on each changed word, the old text in a box underneath, a "NEW PAGE" banner, outlined changed images and Prev/Next buttons — then share it as a link for a client or boss. Use for "what changed between production and staging", "show the client the content changes", "compare main and my branch", "review the redesign before launch", "highlight changed text on the site", "make a review link for this website PR", or any before/after website content check, even if the user never says "diff". Works with any stack (Next.js, WordPress, Laravel, static HTML, any URL).
license: MIT
compatibility: Needs Python 3.9+ and network access to both site versions; ngrok (optional) to share the review link.
---

# Visual Website Diff

Turns any running website into a visual change review. Every page of the NEW version is
compared with the same page of the OLD version, and the NEW site is served with an overlay:
changed words highlighted in yellow, the old text in a black box under each change, new
pages flagged, changed images outlined, and a ‹ Prev / Next › bar to step through changes.
The site's own code is never touched: a small local proxy injects the overlay.

Scripts (Python standard library only, plus one browser script):
- `scripts/pagediff.py` — fetches every page from both versions and writes one JSON of
  changes per page.
- `scripts/review_proxy.py` — serves the NEW site with the overlay injected.
- `scripts/mark.js` — the overlay that runs in the reviewer's browser.

## Why it works this way

- **Rendered pages, not source code.** `pagediff.py` diffs the text people actually see,
  split into blocks (paragraphs, list items, table cells, headings, nav links). Diffing
  source files misses text built by templates and marks unchanged text that shares a phrase.
- **Old text inline, under the change.** Reviewers compare old and new without switching
  tabs. Floating callouts were tried and dropped: they covered neighbouring content and got
  read as page text.
- **A proxy instead of edits.** Nothing has to be added to the site and later remembered
  and removed before a commit.
- `pagediff.py` and `mark.js` split pages into blocks with the same rules (BLOCK, SKIP and
  nav-link lists). If you change one, change the other, or nothing will match.

## Workflow

### 1. Get both versions running

The NEW and OLD versions each need a URL:

| Situation | OLD | NEW |
|---|---|---|
| Staging vs production | `https://example.com` | `https://staging.example.com` |
| Feature branch vs main | main, run on another port | the working tree, e.g. `http://localhost:3000` |
| Before vs after a content edit | a copy or backup on another port | the edited site |

To run a branch next to the working tree without switching branches:

```bash
mkdir -p /tmp/old && git archive main | tar -x -C /tmp/old
cp -a node_modules /tmp/old/            # JS sites: reuse dependencies
cd /tmp/old && npx next dev -p 3001     # or the stack's own dev/serve command
```

Pages must contain their text in the HTML the server returns (server-rendered or static).
A purely client-rendered app needs a pre-render step first.

### 2. Compute the changes

```bash
python3 scripts/pagediff.py --new http://localhost:3000 --old http://localhost:3001 --out review/pages
```

- Pages come from `/sitemap.xml`. Use `--sitemap /wp-sitemap.xml` for WordPress, or
  `--paths pages.txt` (one path per line) when there is no sitemap; `--max` caps the count.
- The output lists the number of changes per page, `NEW PAGE` where the old version has no
  such page, and `SKIPPED` where the new version did not answer 200.
- A local HTTPS site with its own certificate (DDEV, Valet, mkcert) fails the certificate
  check; add `--insecure` to both scripts.
- Then copy the overlay next to the data: `cp scripts/mark.js review/`.

### 3. Serve the review

```bash
python3 scripts/review_proxy.py --target http://localhost:3000 --review-dir review --port 8790
```

Open `http://localhost:8790`. Every page of the NEW site is there with the overlay; links
stay on the proxy. The proxy listens on 127.0.0.1 only. Run long-lived commands in the
background.

### 4. Check every page before sharing

Each page sets `window.__vwdMarked` (`entries`, `matched`, `ranges`, `spots`);
`matched` must equal `entries`. Report any page where it does not. To check all pages from
one tab, run this in the browser on the review URL and read `window.__vwdAudit` a minute
later:

```js
window.__vwdAudit={done:false,out:[]};(async()=>{const sm=await (await fetch('/sitemap.xml')).text();
for(const p of [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m=>new URL(m[1]).pathname)){
const f=document.createElement('iframe');f.style.cssText='position:fixed;width:1280px;height:900px;opacity:0;pointer-events:none';
f.src=p;document.body.appendChild(f);await new Promise(r=>{f.onload=r;setTimeout(r,30000)});let m=null;
for(let i=0;i<24&&!m;i++){await new Promise(r=>setTimeout(r,500));m=f.contentWindow.__vwdMarked;}
window.__vwdAudit.out.push(p+' '+(m?m.matched+'/'+m.entries:'NO RUN'));f.remove();}window.__vwdAudit.done=true;})();
```

### 5. Share the link

A staging site becomes reachable from the internet, so protect the link with a password
(8 to 128 characters) through an ngrok traffic policy:

```bash
cat > review-auth.yml <<'YAML'
on_http_request:
  - actions:
      - type: basic-auth
        config:
          credentials:
            - "review:CHOOSE-A-PASSWORD"
YAML
ngrok http 8790 --traffic-policy-file review-auth.yml
```

The public URL is in `curl -s localhost:4040/api/tunnels`. Give the reviewer the URL, the
user name and the password; on a free ngrok account they also click **Visit Site** once.
The link stops working when ngrok or the machine stops, and a restart gives a new URL.

### 6. After content changes

Re-run step 2. Open pages pick the new data up on reload.

## Without the proxy

When the reviewer should use the site's own dev server or domain, put the overlay in the
site instead: copy `review/` to the public folder as `__review/` and load it last in
`<body>`:

```html
<script src="/__review/mark.js" defer></script>
```

On a sub-path (such as GitHub Pages), add `data-root="/sub/path/"`. Never commit these
files; take them out when the review is over.

## What reviewers see

- Yellow on new or changed words only. `?mark=green`, `?mark=blue`, `?mark=orange` or
  `?mark=<hex>` in a URL changes the colour for a site whose own colour is yellow.
- A black box under each changed block: **▲ OLD TEXT** with removed words struck through,
  **▲ NEW — not on the page before**, or **REMOVED HERE** with the deleted text.
- New pages: everything in `<main>` marked, with a "NEW PAGE" banner.
- Changed images: a coloured outline. Collapsed accordions holding a change are opened.
- Bottom right: **‹ Prev · Change 3 / 12 · Next ›**, or "No changes on this page".
- `#change-3` at the end of a page's URL opens that change, and Prev/Next keep the URL in
  step, so a reviewer can copy the link to one change. A site's own `#section` is left alone.
- If the page re-renders after load (hydration, client navigation), the marks redraw.
- Yellow needs the CSS Custom Highlight API (current Chrome, Edge, Firefox and Safari). In an
  older browser the boxes and Prev/Next still work, without the yellow.

## Showing pages to the user in a browser

Open at most 8 tabs at a time and let the user look before opening more.
