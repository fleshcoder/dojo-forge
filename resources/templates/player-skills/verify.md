---
name: verify
description: Verify the current challenge solution using its configured verifier (script, rubric, socratic, or hybrid). Use when the user says "verify", "check", "驗收", "檢查", "我寫完了", "test my solution".
argument-hint: "[challenge-number]"
---

# Verify Challenge Completion

## Step 1: Identify Challenge & Verifier
1. Read `engine/validation.md`, `.player/progress.yaml`, and `engine/rules.md` → Files From an Older Version (for a chapter without `answer-key.md`).
2. Locate the target challenge file (`curriculum/chXX-*/challenges/XX-*.md`), using `$ARGUMENTS` if provided or the active challenge otherwise.
3. Inspect its YAML frontmatter (`verifier`, `verify_command`, `rubric_path`, `deliverable_path`).

## Step 2: Execute Verification Strictly
- **`script`**: Run `verify_command` directly in the terminal. Never guess the result.
- **`rubric`**: Read `deliverable_path` (if file-based) or the player's submission, read hidden `rubric_path` silently, and apply **Binary Checks + Evidence-Quoted Grading + Red Flag Check** from `engine/validation.md`.
- **`socratic`**: Read hidden `rubric_path` silently and check `.player/progress.yaml` → `checkpoint.socratic_probes_done`. Skip probes already answered in earlier turns/sessions; deliver remaining Edge-Case Probes one by one (after each answered probe, update `checkpoint.socratic_probes_done` and save the player's verbatim key sentences to `checkpoint.socratic_quotes`). Once answered, evaluate the rubric's Binary Checks and all `Mastery Signals` with **Evidence-Quoted Grading**, quoting from this session or from `socratic_quotes`.
- **Hybrid (`script+rubric` / `rubric+socratic`)**: Run both parts; both must pass.

## Step 3: Report & Follow-Up
1. Render the unified `[PASS] / [FAIL]` verification block from `engine/validation.md` — verbatim evidence on every PASS, specific observable gaps on every FAIL. NEVER leak answers or show the raw rubric.
2. Then follow `engine/validation.md` → "When All Checks Pass" or "When Some Checks Fail" step by step. That file is the single definition of the debrief, progress/journal updates, and what comes next.
