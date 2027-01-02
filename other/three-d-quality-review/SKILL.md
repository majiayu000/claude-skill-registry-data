---
name: three-d-quality-review
description: "Use when reviewing 3D work. Inspect, evidence, gate."
version: 0.5.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, quality, review, animation, evidence, contacts]
    related_skills: []
---
# Independent 3D Quality Review

A proposed method for evaluating a real deliverable against the current brief.
The critic produces observations and reproducible requests, not covert fixes.
This skill serves on-demand delegation; no bot configuration or persistent activation.

## When to Use
- Review blocking, animation, contacts, look, compositing or final delivery.
- Verify a fix and decide what remains observable or blocking.
- Do not use it to declare overall quality from tests alone or from isolated stills.

## Prerequisites
- Receive the brief, acceptance criteria, exact version and review scope.
- Read `procedural-blender-animation/references/agent-contract.md` if the pilot provides it; do not assume this file is available.
- If it is absent, have the local contract made explicit; do not modify the pilot skill.
- Identify the author, independent critic, rig/body/hands/look owners and approver.
- Check the actual availability of media, players and listening means; do not invent observations.
- Request an external review if the critic is also the author; declare the conflict in the meantime.
- Keep sources read-only; write only the report and evidence in the assigned writer.

## Working documents
- `references/workbench.md`: coverage matrix, diagnostics and an unexecuted exercise.
- `templates/handoff.md`: report to fill in and requests to owners.
- `templates/artistic-review.md`: the artistic pass against references and story, kept separate from the technical audit.
- The project's quality contract (`procedural-blender-animation/references/visual-quality-contract.md`): criteria, gates and the evidence each gate needs.
- Every finding must link version, frames/timecodes, method and accessible evidence.

## Procedure

### 1. Define what is being judged
- Break the brief down into observable criteria: intent, rhythm, weight, contacts, readability, look and delivery, per mandate.
- Start from the quality contract's criteria when one exists; flag any criterion that is only an adjective ("cinematic", "premium") as unreviewable until it names what is visible.
- Note the deliverable's stage; do not fault a blocking pass for a finish that was not requested.
- List shots, ranges, cameras, visible regions and risk cases.
- Separate required criteria, optional observations and out-of-scope areas.
**Output:** coverage matrix and criteria before the verdict.

### 2. Verify the identity of the evidence
- Confirm file, version, range, frame rate and source/timeline correspondence.
- Identify proxy, final render, working view and delivery view; they do not prove the same things.
- Note any difference in resolution, framing, speed or color that limits the reading.
- A missing image, an impossible playback or an unknown version stays explicitly not observed.
**Output:** identifiable corpus, evidence gaps declared.

### 3. Watch at real speed
- Examine the full modified shot and its cuts in context at the delivery frame rate.
- Judge intent, timing, accelerations, weight, support and useful secondary actions.
- Note drift, floating, jitter, sliding and unintended direction changes.
- Never give a motion GO on a contact sheet of stills, even if the poses are good.
- If the tool does not allow real temporal playback, request a suitable playback and mark NOT_OBSERVED.
**Output:** localized temporal observations or a block on motion validation.

### 4. Slow down and examine transitions
- Review risky passages in slow motion, then dense consecutive frames around events.
- Include approach, contact, loading, hold, release and exit when relevant.
- Examine silhouettes, deformations, trajectories, orientation, occlusion and continuity between poses.
- Keep source and timeline indices; slow motion is not evidence of real-speed rhythm.
- Describe visible defects without stating the rig or production intent as fact.
- Separate a visual reading ("the object looks resting or held") from a scene property ("the object is on the ground or attached"): perspective and occlusion create the first without proving the second. One image demonstrates neither stillness nor a real trajectory.
**Output:** reproducible visual evidence, not just captures of the extremes.

### 5. Complement with numerical probes
- Define units, space, objects, inclusive/exclusive bounds, sampling step and count, justified tolerances and evaluation method. Check the list of instants actually evaluated, including contact activation and release: a file name or report key proves neither half-frame sampling nor coverage of the whole action.
- Distinguish measured value, chosen threshold and perceptual conclusion; do not merge them.
- For contacts, load the intended tool only if it actually exists; see the workbench.
- Sampled positions/orientations and clearances certify neither the whole surface nor unmeasured intervals.
- Compare the threshold the check used with the one in the brief and in earlier versions: a PASS can come from a threshold relaxed along the way rather than from a fix. Report the measured value against the original target, as a deviation to accept or refuse on the image, not as a success.
- A green probe does not cancel a visual defect; a red probe requires checking its reference frame.
- Do not invent any other automated audit or announce the execution of an absent tool.
**Output:** measurements attached to their coverage and limits, separate from visual observations.

### 6. Examine look and finishing per mandate
- Compare lighting, materials, readability, edges, alpha and temporal stability with the approved intent.
- Check spatial and temporal continuity, canvas, range, color and any double transform.
- Check metadata and samples of the exact encoded file, not just its source preview.
- Check text legibility with its real margins and on-screen duration at delivery size; an enlarged contact sheet validates neither a line shown too briefly nor text touching the edge.
- To qualify style stability, separate constant-style segments, intended transitions and camera moves; a low mean difference on a freeze proves neither the absence of local flicker nor the stability of the whole film.
- Before a long final render, require one final-quality control frame per shot after integration: material, light and staging interactions often appear only in the assembled shot.
- Compare against approved stills and earlier approved versions: differences outside the zones the stage was allowed to change are regressions until explained.
- For sound: distinguish sync, level/clipping measurements and actual listening.
- Without listening available, state NOT_OBSERVED; never infer intelligibility from measurements alone. A rise in level around a cue confirms an energy change, not the right musical hit or the absence of an audible click. Give the human reviewer a complete preview with the timecodes to check, and record their answer, instead of piling up excerpts that miss the cuts.
**Output:** documented status of the finishing criteria actually examined.

### 6b. Run the artistic pass separately
- Fill `templates/artistic-review.md` against the references and the story: visual level per criterion, staging and cinematic language, effects credibility, motion and acting, with evidence for each line.
- Give it to a fresh agent that did not author the work. When a first impression is wanted, show previous verdicts only after that agent's own viewing, and keep the first impression separate from the later comparison with the brief.
- Find structural causes and unreadable intentions before proposing micro-fixes. Tell a storyboard weakness from an execution weakness; resolution, sampling or polish never cure a story or staging problem.
- Base findings on sequences and timecodes, stating what is visible on frames, what is inferred from durations and what needs continuous playback or listening; candour does not license invented temporal perception.
- **Judge the intended effect, not only the defects.** When the film must provoke a reaction (desire, emotion, fear, purchase), give one review to a fresh agent in the role of the domain expert (the trade of the subject and a director of the genre), apart from the 3D audit: a series of technical reviews can fix every defect and approve a film that provokes nothing. Run it from the animatic and the first clip, since it bears on concept, subject scale and action, too costly to change after the final render. Mandate, inputs and use of the result: `references/workbench.md`, "Review by a domain expert".
- To compare two cuts or audit a staging, follow `three-d-mise-en-scene/references/audit-protocol.md` and `three-d-mise-en-scene/references/blind-evaluation.md`.
- Deliver a few rebuild priorities and the choices to discuss with the client before production resumes; a request for critique is not an implicit mandate to modify or re-render the film.
- Report it beside, never inside, the technical audit: green probes, a passing contract linter or a decodable file are not artistic approval, and a beautiful frame does not cancel a failed probe.
**Output:** an artistic verdict per criterion with evidence, independent of technical statuses.

### 7. Issue actionable defects
- Give a stable identifier, justified severity, impact, version and reproducible frames.
- Describe the observed fact, the evidence and the reproduction conditions before any possible cause.
- Label the cause "hypothesis to verify" until a diagnosis establishes it.
- Assign an owner and a revalidation criterion, without imposing an out-of-mandate solution.
- Modify neither rig, nor body, nor hands, nor look; pass requests to their owners.
**Output:** prioritized list with no unsupported opinions; no numeric scores, except in the artistic review, where they serve to compare two versions.

### 8. Review the fix and deliver the verdict
- Compare the new version with the initial defect; redo the affected observations and nearby regressions.
- Require temporal playback of a motion fix, even if the new still pose looks correct.
- Distinguish resolved, persistent, regression and not reviewed; do not recycle evidence from an old version.
- Pass the report and its limits to the pilot; the critic proposes a pass, the pilot decides final approval.
**Output:** independent handoff with criteria, coverage and reasoned status.

## Statuses and severity
- PASS: defined criteria satisfied on the version and scope actually observed.
- REVISE: confirmed defect requiring a fix; BLOCKED: a required dependency prevents the review.
- NOT_OBSERVED: criterion not examined; this is neither a success nor proof of a defect.
- Blocking: invalidates an essential requirement or prevents delivery; major: clearly alters the expected reading.
- Minor: limited deviation without essential compromise; justify every severity by the brief and impact.
- An open blocking defect or missing critical evidence forbids an overall GO.

## Pitfalls
- Occlusion and off-screen areas reduce the evidence; do not invent what happens behind a surface.
- A diagnostic camera reveals mechanisms but does not replace the delivery view.
- Passing tests, decodable media or an expensive render do not prove artistic quality.
- A declared self-review does not become independent through a verbal change of role.
- **A spaced sheet does not validate character animation.** Before accepting an animated batch, examine consecutive frames cropped on each limb, over several gestures: ripple, varying length and a jumping elbow vanish between two distant thumbnails. A limb defect reported in several shots is not minor: it points at the method, not at a pose.
- **A defect seen on one frame of a repeated action returns at every cycle** (step, beat, rotation, swing). Before asking for the fix, go through every frame of the shot and list all the ranges affected; otherwise only the first is corrected and the shot is rendered once too often.
- **Golden poses:** compare the render with the visual reference only, same camera and same size. The opposite view helps to read depth; a difference with it is not a defect unless it reveals a body error (floating support, reversed joint, detached limb). Method: `three-d-body-animation/references/pose-fidelity.md`.
- Judge the technique and the choice of gesture separately: a clean motion can tell the wrong action. Ask what is read without sound or text.
- **Identify the faulty object before fixing or naming it.** A spot or a glint often looks like another element of the set: project the suspects into the camera and compare with the pixel, or cast a ray from it. A fix on the wrong object changes nothing and costs a full cycle; look at the same framing again afterwards to confirm that the defect is gone.
- Repeating NOT_OBSERVED from stage to stage without naming who will observe it, and when, is a planning defect to report to the pilot.
- Agents overrate their own look work (PASS on materials that still read waxy or plastic). Judge close-ups at full resolution yourself and give the client a verdict per element: progress made, and what still reads as CG.
- A fix whose before/after crops of the same frame are identical targets the wrong cause; do not accept it, ask for the cause.
- A GO must not erase the remaining weaknesses. Before a long render, compare each main element with the reference, crop against crop at full resolution, and attach the list of accepted deviations with the shots and durations where they show. A material or contact defect on the main subject, visible in close-up or in the final shot, stays at least major even when every requested fix is done: a re-review limited to those fixes misses what the first one did not report.
- Compare each new version with the reference AND with the previous version, element by element, at equal size: a pass that raises the overall level can degrade a material that already worked. Report steps back together with progress.
- Look for unintended readings: view each organic shape (run, fold, smoke, folded part) alone, in close-up and in silhouette, and ask what it resembles out of context. A run that suggests a limb, or an object that suggests another, takes all the viewer's attention while measures and likeness are good. It is a shape defect for modeling; no texture fixes it. For a material that deforms, check every frame of the deformation, since the unwanted reading often appears between two good key frames. Do this before calling a shot the best one.
- A contact sheet (one frame every N plus full-resolution crops) is evidence of composition and defects, not of rhythm; report "real-time playback: NOT_OBSERVED" when only stills were seen.

## Verification
- [ ] Independent critic identified, or the conflict is explicitly blocking for the independent review.
- [ ] Version, coverage, visibility and unobserved ranges are stated.
- [ ] Motion judged at real speed, in slow motion and on dense frames, or no temporal GO.
- [ ] Visual observations and numerical probes are separated with their limits.
- [ ] Artistic pass recorded separately from the technical audit, against the contract's criteria.
- [ ] Reproducible defects, severity, hypotheses and owners are explicit.
- [ ] No file outside the writer was fixed; every status is backed by its evidence.
