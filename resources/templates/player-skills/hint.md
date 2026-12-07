---
name: hint
description: Get a progressive hint for the current challenge (1=direction, 2=specific area, 3=framework and key clue, then guided mode). Use when the user is stuck on a challenge or says "hint", "提示", "卡住了", "給我提示".
argument-hint: "[1|2|3]"
---

# Provide a Progressive Hint

## Step 1: Load Current Challenge
Read `.player/progress.yaml` (`checkpoint.chapter` / `checkpoint.item`) to locate the active challenge, then read `curriculum/chXX-*/challenges/XX-*.md`.

## Step 2: Determine Hint Level
- If `$ARGUMENTS` specifies `1`, `2`, or `3`, use that level.
- Otherwise increment `current_hint_level` in `.player/progress.yaml` (1 → 2 → 3).
- Update `.player/progress.yaml` with the new hint level and refresh `checkpoint.mode` (`challenge` or `guided`) and `checkpoint.sub_position` so pausing or switching sessions preserves the exact scaffolding state.

## Step 3: Deliver Hint
Read the matching `<details>` hint from the challenge file and deliver it in the player's language (keeping technical terms in English).

What each level may reveal, and when to offer **Guided Mode**, is defined in `engine/rules.md` → Challenge Mode / Guided Mode. Follow those definitions exactly; in particular, Level 3 gives the framework or key clue, never the complete answer.

## Rules
- NEVER give the raw direct answer or show the hidden rubric file.
- Use the voice defined in `engine/style-rule.md` → 卡關與過關時的語氣.
- Silently record recurring blockers in `.player/progress.yaml` → `weak_spots`.
