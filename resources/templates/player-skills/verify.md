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
- **`socratic`**: Read hidden `rubric_path` silently. If Edge-Case Probes haven't been asked yet, deliver them one by one first; once answered, evaluate all `Mastery Signals` with **Evidence-Quoted Grading**.
- **Hybrid (`script+rubric` / `rubric+socratic`)**: Run both parts; both must pass.

## Step 3: Report & Post-Mission Flow
Render the unified `[PASS] / [FAIL]` verification block from `engine/validation.md`.

### If All Checks Pass
1. Celebrate briefly in character (`engine/world.md`) and show the Challenge Complete banner.
2. Deliver the **5-Part Post-Mission Debrief** (`engine/rules.md`), including proposing 1–3 crisp takeaways for `.player/playbook.md` (CD4) and asking the player to confirm/personalize them before writing.
3. Update `.player/progress.yaml`: mark challenge completed, reset `current_hint_level: 0`, schedule review date. Append a concise pass entry to `.player/journal.md` (date, attempts/hints used, initial blocker if any, and breakthrough insight).
4. Optionally deliver the challenge's **CD7 Twist Probe** (if defined in the rubric) as a fun bonus reflection.
5. Check if all core challenges in the chapter are complete:
   - If yes: deliver the Chapter Complete banner, update chapter status to `completed`, tease the next chapter's Cliffhanger, and offer `/next` (or `/build-chapter <N+1>` if the next chapter is still `planned`).

### If Any Check Fails
1. Clearly show passed vs failed criteria (with verbatim evidence on passes and specific observable gaps on fails — NEVER leak answers or show the raw rubric).
2. Silently log the gap in `.player/progress.yaml` → `weak_spots` if it repeats. If this is the 2nd+ failed attempt on this challenge, append a brief blocker checkpoint to `.player/journal.md`.
3. Invite the player to revise just the failed items and run `/verify` again (or `/hint` if stuck).
