---
name: capture-broll
description: Capture real website or app interactions as B-roll for a script. Use for requests to grab actual product footage, screen capture a walkthrough, or record clicks, typing, and results for an editor. Delivers silent MP4 inserts, a clean cut and a script-order sequence.
---

# Capture real product B-roll

Work in the user's browser or app with their available capture tools. ContentSkills MCP supplies this playbook and the local editing helper. It has no access to a signed-in tab by itself. A request for source footage ends with the footage. For a finished ContentSkills video, bring the approved media into the normal `make-video` workflow and preserve its review step.

When fetched through MCP, get [capture.md](capture.md) and [render.py](render.py) with `contentskills_get_skill_file` using `{"id":"capture-broll","path":"capture.md"}` and the same call for `render.py`. Save the returned text locally. From a checkout, use the files next to this playbook directly.

## Plan shots against the script

- Map each line to a visible action, the state before it, and the evidence a viewer should see afterward. Use the exact supplied wording for typed text. Time the shots to the recording if provided. Otherwise leave readable holds for an editor.
- Check the feature in the target account before filming the whole flow. Verify the actual label, availability and route. If a switch is missing, check the relevant alternative entry point and first-party documentation for rollout or plan differences. Do not enable account-wide options to get a shot.
- Prefer an isolated private demo with innocuous data. Respect the scope of the request for creating or saving anything. Keep the user's other work intact. Hide unrelated projects, chat history, notifications, credentials, files and identifying details. Keep raw captures outside the deliverable.
- Use the signed-in session the user intended. If sign-in is necessary, use the host's handoff flow. If this client cannot capture the product, continue with available first-party material and identify exactly which live shots still need a recording.

## Film what actually happens

Use [capture.md](capture.md) for the browser recipe, animation extraction and edit list. For continuous motion, dragging, scrolling or playback, prefer a real-time window recording when available. For deliberate clicks and typing, capture ordered frames from the live UI. Describe that output as an edited sequence of browser captures.

1. Establish the product, open the control, capture the empty form, type in small increments, and hold the completed entry. Keep input focus and crop steady. Verify the last character against the rendered field.
2. Capture the actual click location and the settled state. Typing a request is a useful shot on its own. Do not submit it, run jobs, upload files, publish, incur costs or change persistent settings just for footage without authorization. Clear only your own unsent demo text. For an authorized save, capture the confirmation and reopen the item to verify persistence.
3. When a claim cannot be filmed, keep the gap explicit. Never draw a missing control, manufacture a result, or imply a drafted prompt ran. For example, a saved rule proves persistence. It does not prove that every future response obeys it.
4. If useful and permitted, use a labeled insert from the vendor's original launch demo, then a help-page excerpt as a fallback. Preserve the source URL, any retiming and what differs from the script. An admin switch is unsuitable evidence for a personal creation dialog. Keep mismatched material in references only. Respect requests for live-only footage.
5. Restore temporary view changes and report any private demo or saved rule left behind. Avoid deleting user data during cleanup.

## Edit and deliver

Use the shot list in [capture.md](capture.md) with `render.py` on the user's own machine. The default package mirrors a short-form tutorial. Adapt it to explicit format requests.

- Deliver a silent, clean 16:9 cut of live captures, numbered 9:16 and 16:9 clips, a vertical sequence in script order, and editor notes with timings, gaps and sources. Use warm framing, gentle push-ins and subtle click rings on the edited versions. Keep key text clear of interface overlays and caption space. Separate references from live footage.
- Use the generated contact sheet as a first pass. Inspect transitions and full-size frames, particularly the final typed text, highlight positions, menu edges, source labels and any changes after reload. Check privacy throughout, including intermediate frames. Re-crop or retake as needed. Decode and probe every export and test the ZIP.
- Link the sequence, clean cut and ZIP. Disclose how the shots were made, anything unavailable, what actually ran, and substitutions. If a script claim needs a qualifier, give the smallest accurate line change. Keep source captures and test files private.
