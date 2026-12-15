#!/usr/bin/env python3
"""Build a private, printable application packet from a reviewed JSON file."""

import argparse
from datetime import date
from html import escape
import os
from pathlib import Path
import re
from urllib.parse import parse_qsl, urlsplit


def text(value, field, *, blank=False):
    """Only insert reviewed text in HTML text nodes or quoted attributes."""
    if (not isinstance(value, str) or not (blank or value.strip())
            or not value.replace("\n", "").isprintable()):
        raise ValueError(f"Check the text in {field}")
    return escape(value.strip())


def items(value, field, *, optional=False):
    if not isinstance(value, list) or not (optional or value):
        raise ValueError(f"Check the list in {field}")
    return value


def listing(url, checked):
    """Validate the supplied public URL and review date without contacting the employer."""
    if not isinstance(checked, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", checked):
        raise ValueError("Use YYYY-MM-DD for checked")
    if date.fromisoformat(checked) > date.today():
        raise ValueError("The listing check cannot be in the future")
    error = "Use a public HTTPS employer URL without credentials or private tokens"
    if not isinstance(url, str) or re.search(r'[\s\\<>"`]|%(?![\da-f]{2})|%(?:[01][\da-f]|7f)', url, re.I):
        raise ValueError(error)
    parts = urlsplit(url)
    host = parts.hostname or ""
    if (parts.scheme != "https" or parts.netloc.lower() not in (host, host + ":443")
            or len(host) > 253 or "." not in host or not host.split(".")[-1].isalpha()
            or host.endswith((".local", ".localhost", ".internal"))
            or not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                       for label in host.split("."))):
        raise ValueError(error)
    private = {"access_token", "api_key", "password", "signature", "x-amz-signature", "sig", "token"}
    if any(k.lower() in private for k, _ in parse_qsl(parts.query + "&" + parts.fragment)):
        raise ValueError(error)
    return text(url, "url"), host


def position(job):
    if not isinstance(job, dict):
        raise ValueError("Each position must be an object")
    title = text(job.get("title"), "title")
    employer = text(job.get("employer"), "employer")
    dates = text(job.get("dates"), "dates", blank=True)
    bullets = "".join(f'<li>{text(b, "bullet")}</li>' for b in items(job.get("bullets"), "bullets"))
    return f"""<section class="job"><header><h3>{title}</h3>
<p>{employer} <span>{dates}</span></p></header><ul>{bullets}</ul></section>"""


def answer(row, number):
    if not isinstance(row, dict):
        raise ValueError("Each question and answer must be an object")
    question = text(row.get("question"), "question")
    body = text(row.get("answer"), "answer")
    return f"""<section class="answer"><h3>{question}</h3><p id="a{number}">{body}</p>
<button data-copy="a{number}" aria-label="Copy answer {number}">Copy answer</button>
<span role="status"></span></section>"""


STYLE = """
*{box-sizing:border-box}
body{margin:0;background:#f7f6f1;color:#13243c;font:16px/1.53 system-ui,sans-serif;overflow-wrap:anywhere}
main,.wrap{width:min(1120px,92%);margin:auto}
.top{background:#13243c;color:white;padding:2rem 0}
.wrap,.actions{display:flex;align-items:center;justify-content:space-between;gap:1rem;flex-wrap:wrap}
h1,h2,h3,p,ul{margin:0}
h1,.name{font:normal clamp(2.1rem,5vw,3rem)/1.12 Georgia,serif;letter-spacing:-.03em}
h2{font-size:1.26rem;margin-bottom:.8rem}h3{font-size:1.03rem;line-height:1.42}
.label,article h2{color:#08684f;font-size:.81rem;font-weight:750;letter-spacing:.11em;text-transform:uppercase}
.top .label{color:#8debc7;margin-bottom:.55rem}.meta{font-size:.875rem;color:#d4deed;margin-top:.65rem}
button,a{display:inline-block;font:600 .94rem/1.3 system-ui,sans-serif;cursor:pointer;border:0;
border-radius:.5rem;text-decoration:none;padding:.75rem 1rem;background:#204edd;color:white}
a{background:#b4f1d8;color:#13243c}button:hover,a:hover{text-decoration:underline}
:focus-visible{outline:3px solid #ee9946;outline-offset:3px}
main{display:grid;grid-template-columns:1.45fr 1fr;gap:1.5rem;padding:1.8rem 0}
article,.panel{background:white;border:1px solid #dcdedc;padding:clamp(1.2rem,3vw,2.4rem);border-radius:.7rem}
article{border-top:5px solid #08684f}article h2{margin-top:1.6rem;border-top:1px solid #dcdedc;padding-top:1rem}
article header p{color:#46556b}article header span{float:right}
ul{padding-left:1.2rem}li{margin-top:.55rem}li::marker{color:#08684f}
.job+.job,.answer+.answer{border-top:1px solid #dcdedc;margin-top:1.3rem;padding-top:1.3rem}
aside,.left{display:grid;align-content:start;gap:1.5rem;min-width:0}
.panel{padding:1.35rem}.practice{background:#e3f4ec;border-color:#c3dfcf}
p,li{white-space:pre-line}.answer p,#update{margin:.65rem 0 1rem}
.panel button{background:#edf1ff;color:#204edd}.panel [role=status]{font-size:.9rem;color:#08684f}
label{display:flex;gap:.75rem;align-items:flex-start;cursor:pointer;margin-top:.75rem}
input{flex:none;width:1.15rem;height:1.15rem;margin:.21rem 0 0;accent-color:#08684f}
.note{font-size:.92rem;color:#46556b;margin-top:.8rem}
@media(max-width:850px){main{grid-template-columns:1fr}.actions{justify-content:start;gap:.65rem}
article header span{float:none;display:block}}
@page{margin:17mm}
@media print{
.screen{display:none!important}
body{background:white;color:black;font:11pt/1.42 Arial,sans-serif}
main,.left,article{display:block;width:auto;padding:0;border:0;margin:0}
article h2,article header,article h3{break-after:avoid}
li,p{break-inside:avoid}
.name{font-size:25pt}
}
"""

SCRIPT = """
document.getElementById('print').addEventListener('click', () => window.print());
for (const button of document.querySelectorAll('[data-copy]')) {
  button.addEventListener('click', async () => {
    const source = document.getElementById(button.dataset.copy);
    const status = button.nextElementSibling;
    try {
      await navigator.clipboard.writeText(source.textContent);
      status.textContent = 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Text selected. Use Copy, Ctrl+C or ⌘C.';
    }
  });
}
"""


def render(data, *, rehearsal=None):
    if not isinstance(data, dict) or not isinstance(data.get("fictional", False), bool):
        raise ValueError("Expected a packet object with an optional boolean fictional flag")
    role, company, name, contact, summary, interview = (
        text(data.get(k), k) for k in ("role", "company", "name", "contact", "summary", "interview"))
    url, host = listing(data.get("url"), data.get("checked"))
    label = "Fictional example" if data.get("fictional") else "Private application"
    key = text(data["key"], "key") + " · " if "key" in data else ""
    jobs = "".join(position(j) for j in items(data.get("positions"), "positions"))
    education = "".join(f'<li>{text(e, "education")}</li>'
                        for e in items(data.get("education"), "education", optional=True))
    if education:
        education = f"<h2>Education</h2><ul>{education}</ul>"
    answers = "".join(answer(row, i) for i, row in enumerate(
        items(data.get("answers", []), "answers", optional=True), 1))
    if answers:
        answers = f'<section class="panel"><h2>Application answers</h2>{answers}</section>'
    destination = ('<a href="https://alfiezgx-dev.github.io/job-search-skills/">View shortlist ↗</a>'
                   if data.get("fictional") else
                   f'<a href="{url}" target="_blank" rel="noopener noreferrer">Open listing ↗</a>')
    checklist = f"""<section class="panel"><h2>Before you submit</h2>
<label><input type="checkbox">Verify the live listing, location and job ID. Check for any previous application.</label>
<label><input type="checkbox">Check every claim and date. Save the CV as PDF with browser headers and footers off. Keep this HTML private.</label>
<label><input type="checkbox">Review the attachment, imported fields, work eligibility, authorship rules and consent choices.</label>
<label><input type="checkbox">Make the final decision and submit the application yourself on the employer’s site.</label>
<p class="note">Ticks stay on this page. Only the CV prints.</p></section>
{answers}
<section class="panel"><h2>Update your agent</h2>
<p>Copy this note, replace the brackets and paste it into your chat. Keep receipts private. If the page timed out, check the outcome before retrying.</p>
<p id="update">{key}{company} · {role} · [date] · [prepared / sent / confirmed / uncertain] · [brief observation]</p>
<button data-copy="update">Copy status template</button> <span role="status"></span></section>
"""
    if rehearsal is not None:
        if (data.get("fictional") is not True or not isinstance(rehearsal, date)
                or rehearsal > date.today() or rehearsal < date.fromisoformat(data["checked"])
                or not (host == "example.org" or host.endswith(".example.org"))):
            raise ValueError("Rehearse only dated fictional example.org packets")
        label = f"Fictional rehearsal · {rehearsal.isoformat()} · Do not submit"
        destination = f'<span class="meta">Mock listing · {url}</span>'
        checklist = f"""<section class="panel"><h2>Practice only</h2>
<p>This exercise uses invented data. Keep it separate from your application history.</p>
<label><input type="checkbox">Confirm that the role and examples belong together.</label>
<label><input type="checkbox">Check who made each decision and which figures belong to the team.</label>
<label><input type="checkbox">Identify one answer that would change the recommendation.</label>
</section>
{answers}
"""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{name} · CV</title><style>{STYLE}</style></head>
<body><header class="top screen"><div class="wrap"><div>
<p class="label">{label} · {company}</p><h1>{role}</h1>
<p class="meta">{host} · {"Demo dated" if data.get("fictional") else "Listing checked"} {data['checked']}</p></div>
<div class="actions"><button id="print">Print CV / Save PDF</button>
{destination}</div>
</div></header>
<main><div class="left"><article aria-label="CV">
<header><p class="name">{name}</p><p>{contact}</p></header>
<h2>Profile</h2><p>{summary}</p><h2>Experience</h2>{jobs}{education}
</article>
<section class="screen practice panel"><h2>Practise for the interview</h2><p>{interview}</p></section>
</div><aside class="screen">
{checklist}</aside></main><script>{SCRIPT}</script></body></html>
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="new private HTML file")
    parser.add_argument("--index", type=Path, help="reviewed proof index for this packet")
    parser.add_argument("--search", type=Path, help="current search file to check against the index")
    parser.add_argument("--rehearse-on", metavar="YYYY-MM-DD",
                        help="historical check for indexed fictional example.org packets only")
    args = parser.parse_args(argv)
    try:
        target = args.out.expanduser()
        if target.suffix.lower() != ".html":
            raise ValueError("Choose a new .html file")
        import proof
        draft = proof.read(args.packet.expanduser())
        if bool(args.index) != bool(args.search):
            raise ValueError("Supply both --index and --search for a checked packet")
        rehearsal = None
        if args.rehearse_on is not None:
            if not args.index or not isinstance(draft, dict) or draft.get("fictional") is not True:
                raise ValueError("Rehearsal requires a fictional packet, --search and --index")
            from shortlist import day
            rehearsal = day(args.rehearse_on, "--rehearse-on")
        if args.index:
            proof.preflight(proof.read(args.search), proof.read(args.index), draft, rehearsal or date.today())
        page = render(draft, rehearsal=rehearsal)
        target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(page)
    except FileExistsError:
        parser.error("Output already exists. Choose a new --out path.")
    except (ValueError, OSError, TypeError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
