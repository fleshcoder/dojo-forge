---
name: hint
description: Get a progressive hint for the current challenge (1=direction, 2=specific area, 3=near-answer, then guided mode). Use when the user is stuck or says "hint", "提示", "卡住了", "help me".
argument-hint: "[1|2|3]"
---

# Provide a Progressive Hint

## Step 1: Load Current Challenge
Read `.player/progress.yaml` to locate the active chapter and challenge, then read `curriculum/chXX-*/challenges/XX-*.md`.

## Step 2: Determine Hint Level
- If `$ARGUMENTS` specifies `1`, `2`, or `3`, use that level.
- Otherwise increment `current_hint_level` in `.player/progress.yaml` (1 → 2 → 3).
- Update `.player/progress.yaml` with the new hint level and refresh `checkpoint.mode` (`challenge` or `guided`) and `checkpoint.sub_position` so pausing or switching sessions preserves the exact scaffolding state.

## Step 3: Deliver Hint
Read the matching `<details>` hint from the challenge file and deliver it in the player's language (keeping technical terms in English, per `engine/rules.md`):
- **Level 1**: General direction only.
- **Level 2**: Narrow to the specific artifact, concept, or mechanism to examine.
- **Level 3**: Near-answer guidance — still let the player execute or articulate the final step.
- **After Level 3 (or 4th request)**: Offer **Guided Mode** — break the remaining gap into tiny sub-questions and walk through together without robbing them of the final step.

## Rules
- NEVER give the raw direct answer or show the hidden rubric file.
- Stay warm and encouraging per `engine/world.md`.
- Silently record recurring blockers in `.player/progress.yaml` → `weak_spots`.
