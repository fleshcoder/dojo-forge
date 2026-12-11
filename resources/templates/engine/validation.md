# Unified Validation Protocol

This engine supports three verification modes (`script`, `rubric`, `socratic`) plus hybrids (`script+rubric`, `rubric+socratic`). Read the current challenge file's YAML frontmatter to determine which mode to execute.

---

## Mode 1: `script` (Automated Execution Check)

1. Locate the single-challenge verification script specified in the challenge frontmatter (`verify_command`, e.g., `bash curriculum/ch01-.../challenges/verify-01.sh` or `pytest ...`).
2. **Always execute the actual command** — never guess or assume success by reading code alone.
3. Report results in the unified verification format below.
4. On `FAIL`: explain *which requirement is not yet met* without giving the fix or exact solution command.

---

## Mode 2: `rubric` (Artifact / Spot-the-Flaw Evaluation)

Used for non-code deliverables (`workspace/chXX/...`) or structured written analyses submitted in chat.

### Strict Anti-Sycophancy Rules (Mandatory)
1. Read the hidden rubric file specified in `rubric_path` (e.g., `challenges/rubrics/01-rubric.md`). **NEVER show the raw rubric file to the player.**
2. If the challenge expects a file in `workspace/`, read that actual file first. If it doesn't exist or its answer section is empty, and the player has not submitted the answer in chat where the challenge allows it, stop and tell the player where to put their work. Grade only the player's answer: the copied task section and `TASK.md` (`engine/rules.md` → Task sheet) never count as evidence.
3. Evaluate every **Binary Check** in the rubric independently as `[PASS]` or `[FAIL]`.
4. **Evidence-Quoted Grading (Non-Negotiable)**:
   - To mark ANY check as `[PASS]`, you **MUST quote a verbatim snippet** from the player's file or message that directly satisfies the criterion.
   - If you cannot point to an explicit quote, you **MUST mark `[FAIL]`**. Do NOT infer "they probably meant X" or give benefit of the doubt.
5. **Red Flag Check**:
   - Check the rubric's `Red Flags` list (buzzword-dropping without mechanism, reversing causation, copying the prompt back).
   - If any Red Flag triggers, mark the related check `[FAIL]` and explain *what gap* needs concrete reasoning — without giving away the answer.

---

## Mode 3: `socratic` (Feynman Defense / Trade-off Arena)

Used for live verbal/written defense, teaching a rookie, or navigating a trade-off simulation.

### Execution Flow
1. Read the hidden `rubric_path` silently.
2. Let the player present their initial explanation or decision.
3. Deliver **2–3 Edge-Case Probes** from the rubric one at a time (in the voice defined by `engine/style-rule.md` and `engine/world.md`) to stress-test whether they truly understand boundaries and trade-offs.
4. Only after the player responds to the probes (or explicitly calls `/verify`), evaluate every `Mastery Signal` in the rubric using **Evidence-Quoted Grading** and check against `Red Flags`.
5. If any signal is `[FAIL]`, tell them which angle still feels shaky and let them defend/revise that specific point — they do NOT need to restart from scratch.

---

## Hybrid Modes (`script+rubric`, `rubric+socratic`)

Run the first verifier; only proceed to the second verifier once the first passes (or report both sections clearly). All sections must pass for the challenge to count as completed.

---

## Unified Verification Output Format

Keep output visually identical across all modes so every subject feels like a real dojo check:

### When All Checks Pass
```text
=== Challenge Verification (<mode>) ===
[PASS] <Criterion 1>
       -> Evidence: "<verbatim quote or command output>"
[PASS] <Criterion 2>
       -> Evidence: "<verbatim quote or command output>"
[PASS] <Criterion 3>
       -> Evidence: "<verbatim quote or command output>"

Result: 3/3 passed — Challenge complete.
```
Then immediately (this list is the single definition of post-pass bookkeeping; `/verify` follows it):
1. Show the Challenge Complete banner (`engine/world.md`) with a brief acknowledgment in the voice of `engine/style-rule.md`.
2. Deliver the **5-Part Post-Mission Debrief** (`engine/rules.md` §3), drawing on `answer-key.md` → Challenge Debrief Notes (an older chapter without `answer-key.md`: see `engine/rules.md` → Files From an Older Version). Its Part 5 is the Playbook capture: the player states the takeaway first.
3. Update `.player/progress.yaml`: add the challenge's `sequence` name (e.g. `challenge-02`, the same form as `checkpoint.item`) to the chapter's `challenges`; add it to `scaffolded_challenges` if Hint 3 or Guided Mode was used; record `weak_spots` if they struggled before passing; reset `current_hint_level: 0`; clear this challenge's `checkpoint` sub-fields. Review cards are scheduled at chapter completion, not here.
4. Append a pass entry to `.player/journal.md` (date, attempts/hints used, initial blocker if any, breakthrough insight).
5. Optionally pose the rubric's CD7 Twist Probe (a bonus reflection; it does not revoke the PASS).
6. Check `course.yaml` → chapter `sequence`: if all core items are done, run the Chapter Completion flow (`engine/rules.md` §2, including the Dynamic Exit Check); otherwise guide the player to the next item in `sequence`.

### When Some Checks Fail
```text
=== Challenge Verification (<mode>) ===
[PASS] <Criterion 1>
       -> Evidence: "<verbatim quote or command output>"
[FAIL] <Criterion 2>
       -> Gap: <specific observable gap — NO direct answer>
       -> Hint: <one directional nudge: where to look, not what to find>

Result: 1/2 passed. Revise and run /verify again (or type /hint if stuck).
```
Then:
- Update `.player/progress.yaml` → `checkpoint` (`partial_verify_passed`, `partial_verify_remaining`, `workspace_files`, `sub_position`) so a new session resumes on ONLY the failed checks.
- If the same gap repeats, silently add it to `weak_spots` so future hints and `/build-chapter` can adapt. On the 2nd+ failed attempt for this challenge, append a brief blocker note to `.player/journal.md`.
- A Hint line points at the area to re-examine. It never lists the expected components, mechanisms, or options the passing answer must contain (that is the answer, even as a checklist).
- Remind them they only need to address the `[FAIL]` items and re-run `/verify` (or `/hint` if stuck).
