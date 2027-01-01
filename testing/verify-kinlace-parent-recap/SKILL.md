---
name: verify
description: Run a whole evening on the fakes and try to break your change. Use before shipping any change to what the program does or what a family sees, not for a change to documents or tests alone.
---

Everything here runs on the repository's fakes: no network, account, device or model. Run it from `app/`, with the environment `scripts/ci-install.sh` or the issue loop made (`.venv/bin/python` in a loop's worktree).

First read a normal evening: `python -m pytest -q -s tests/e2e/evening.py` prints how the run ended, then what the family gets: the Brief as its email's text, the path of the same email's HTML, and its calendar entries. Read them as a parent would: is anything wrong, odd, missing or said twice?

## 1. Run the evening your change is about

Write `app/tests/e2e/verify_scratch.py`, run it the same way, and delete it before you commit:

```python
from evening import show
from nights import normal_night

def test_scratch(harness):
    normal_night(harness, "en")  # then change harness.config, .sources or .model_reply
    show(harness)
    show(harness, day=1)         # the next evening
```

The model is fake: it answers `harness.model_reply`, every evening, until you set another. So a wrong Brief may only be your reply; what the model would be told is `harness.model_prompt()`. `app/tests/README.md` ("Fixtures") has the rest of the harness, `app/tests/e2e/nights.py` the normal night.

## 2. Try to break it

Aim each move that can touch your change at it, and add one that only your change suggests.

- **The same evening twice**: `show` it twice. The second sends nothing ([#776](https://github.com/kinlace/parent-recap/issues/776)).
- **A run cut off halfway**: after an evening that ran (`day=-1`), make a late step raise, such as `family_brief.actions.archive.write` with `monkeypatch`, then `show(harness, "--if-missed", day=0.4)` (a missed evening is caught up for 10 hours only) and the next evening. The catch-up sends no second Brief ([#776](https://github.com/kinlace/parent-recap/issues/776)); the next evening tells the cut-off evening's items again, on purpose, rather than lose one ([#1402](https://github.com/kinlace/parent-recap/issues/1402)).
- **A Source whose sign-in fails**: `harness.sources["gmail"] = RuntimeError("[AUTHENTICATIONFAILED]")`. The Brief says so; with nothing else new and a reply that says nothing, it does from the second evening ([#1343](https://github.com/kinlace/parent-recap/issues/1343)).
- **A message with no date**: a to-do with `"by": None`. No date is made up, that evening or later ([#1361](https://github.com/kinlace/parent-recap/issues/1361)).
- **Two children with the same first name**: give the Kid a full `name` and an `everyday_name`, and a class chat a sender such as `Kati (Mia S:n äiti)`. The prompt tells the two apart ([#1378](https://github.com/kinlace/parent-recap/issues/1378)).
- **A reply that is wrong**: a weekday that isn't the date's ([#1303](https://github.com/kinlace/parent-recap/issues/1303)), or an event whose `refs` name no message of the night, which is dropped ([ADR 0001](https://github.com/kinlace/parent-recap/blob/main/docs/adr/0001-program-verifies-citations.md)).

## 3. Report

Say which commands and evenings you ran and what you saw, quoting the Brief, email or calendar word for word where it matters, and which moves you left out and why. If a run fails to start, report that with its error; don't work around it. Fix what your change broke; a bug that was there before gets its own issue. Last, end the PR description with one line, exactly `Verify: ran, found nothing` or `Verify: ran, found <one sentence>`.
