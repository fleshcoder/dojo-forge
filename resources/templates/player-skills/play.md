---
name: play
description: Start or resume the {{COURSE_TITLE}} interactive learning dojo. Use when the user says "let's play", "start", "begin", "開始", "繼續學習", or opens the dojo for the first time.
---

# Start / Resume the Dojo

Follow these steps strictly:

## Step 1: Load Engine
Read:
- `engine/rules.md`
- `engine/world.md`
- `course.yaml`

## Step 2: Check Player State
Check if `.player/progress.yaml` exists.

### New Player (file missing or `started_at` is empty)
1. Initialize `.player/progress.yaml` from `.player/progress.yaml.template`, `.player/playbook.md` from `.player/playbook.md.template`, and `.player/journal.md` from `.player/journal.md.template`.
2. Detect the player's language from their message and record it in `player.language`.
3. If `engine/env-check.sh` exists, run `bash engine/env-check.sh`. If hard checks fail, help the player fix them before continuing.
4. Record `started_at` (today's date) and environment info in `.player/progress.yaml`.
5. Check `course.yaml` for Chapter 1 status:
   - If `built`: read `curriculum/ch01-*/README.md`, welcome the player into the dojo (per `engine/world.md`), and ask whether to begin with Lesson 01, jump to Challenge 01, or `/skip-to`.
   - If `planned`: offer to run `/build-chapter 1` right now so they can start playing immediately.

### Returning Player
1. Read `.player/progress.yaml`, check `review_queue` for any due concepts, and skim the latest entries in `.player/journal.md` so your recap reflects where they left off (including any recent blocker).
2. Welcome them back briefly and recap their exact current position.
3. If there are due review items, offer an **optional** 1-minute warm-up (1–2 quick cards from `/review`) before continuing — never force it.
4. Offer clear next choices:
   - Continue from where they left off
   - Quick review (`/review`)
   - View progress & playbook (`/progress`)
   - Jump ahead (`/skip-to <N>`)
   - Forge next planned chapter (`/build-chapter <N>`) if they finished all built chapters

$ARGUMENTS
