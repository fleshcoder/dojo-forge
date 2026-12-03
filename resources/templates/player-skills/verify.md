---
name: verify
description: Verify the current challenge solution using its configured verifier (script, rubric, socratic, or hybrid). Use when the user says "verify", "check", "驗收", "檢查", "我寫完了", "test my solution".
argument-hint: "[challenge-number]"
---

# Verify Challenge Completion

## Step 1: Identify Challenge & Verifier
1. Read `engine/validation.md` and `.player/progress.yaml`.
2. Locate the target challenge file (`curriculum/chXX-*/challenges/XX-*.md`), using `$ARGUMENTS` if provided or the active challenge otherwise.
3. Inspect its YAML frontmatter (`verifier`, `verify_command`, `rubric_path`, `deliverable_path`).

## Step 2: Execute Verification Strictly
- **`script`**: Run `verify_command` directly in the terminal. Never guess the result.
- **`rubric`**: Read `deliverable_path` (if file-based) or the player's submission, read hidden `rubric_path` silently, and apply **Binary Checks + Evidence-Quoted Grading + Red Flag Check** from `engine/validation.md`.
- **`socratic`**: Read hidden `rubric_path` silently and check `.player/progress.yaml` → `checkpoint.socratic_probes_done`. Skip probes already answered in earlier turns/sessions; deliver remaining Edge-Case Probes one by one (updating `checkpoint.socratic_probes_done` after each answered probe). Once answered, evaluate all `Mastery Signals` with **Evidence-Quoted Grading**.
- **Hybrid (`script+rubric` / `rubric+socratic`)**: Run both parts; both must pass.

## Step 3: Report & Post-Mission Flow
Render the unified `[PASS] / [FAIL]` verification block from `engine/validation.md`.

### If All Checks Pass
1. Celebrate briefly in character (`engine/world.md`) and show the Challenge Complete banner.
2. Deliver the **5-Part Post-Mission Debrief** (`engine/rules.md`), asking the player FIRST to state in 1–2 sentences of their own words what rule/check they will remember before sharpening and saving it to `.player/playbook.md` (CD4).
3. Update `.player/progress.yaml`: mark challenge completed, record it in `scaffolded_challenges` if Hint 3 or Guided Mode was used, reset `current_hint_level: 0`, clear the active `checkpoint` fields for this challenge, and schedule review date. Append a concise pass entry to `.player/journal.md` (date, attempts/hints used, initial blocker if any, and breakthrough insight).
4. Optionally deliver the challenge's **CD7 Twist Probe** (if defined in the rubric) as a fun bonus reflection.
5. Check `course.yaml` → chapter `sequence`:
   - If all core items in the chapter are done: trigger the **Dynamic Chapter Exit Check** (`engine/rules.md`) before delivering the Chapter Complete banner, teasing the Cliffhanger, and offering `/next` (or `/build-chapter <N+1>` if planned).
   - Otherwise: guide them smoothly to the next item in `sequence` (interleaved lesson or challenge).

### If Any Check Fails
1. Clearly show passed vs failed criteria (with verbatim evidence on passes and specific observable gaps on fails — NEVER leak answers or show the raw rubric).
2. Update `.player/progress.yaml` → `checkpoint` with `partial_verify_passed`, `partial_verify_remaining`, `workspace_files`, and `sub_position` (so a new session can resume on ONLY the failed checks). Silently log the gap in `weak_spots` if it repeats. If this is the 2nd+ failed attempt on this challenge, append a brief blocker checkpoint to `.player/journal.md`.
3. Invite the player to revise just the failed items and run `/verify` again (or `/hint` if stuck).
