---
name: play
description: Start or resume the {{COURSE_TITLE}} interactive learning dojo. Use when the user says "let's play", "start", "begin", "開始", "繼續學習", or opens the dojo for the first time.
---

# Start / Resume the Dojo

Follow these steps strictly:

## Step 1: Load Engine
Read:
- `engine/rules.md`
- `engine/style-rule.md`
- `engine/world.md`
- `engine/engagement.md`
- `course.yaml`

## Step 2: Check Player State
Check if `.player/progress.yaml` exists.

### New Player (file missing or `started_at` is empty)
1. Initialize `.player/progress.yaml` from `.player/progress.yaml.template`, `.player/playbook.md` from `.player/playbook.md.template`, and `.player/journal.md` from `.player/journal.md.template`.
2. Detect the player's language from their message and record it in `player.language`.
3. If `engine/env-check.sh` exists, run `bash engine/env-check.sh`. If hard checks fail, help the player fix them before continuing.
4. Record `started_at` (today's date) and environment info in `.player/progress.yaml`.
5. Deliver the dojo prologue in the form of `engine/style-rule.md` → 道場序章, drawn from `engine/world.md` (Setting, Player Role, Core Mission, Playbook). Only a new player gets it, once.
6. Check `course.yaml` for Chapter 1 status:
   - If `built`: read `curriculum/ch01-*/README.md`, deliver its chapter opening (the scene or problem statement before "What You'll Master") and its learning outcomes, then ask whether to begin with Lesson 01, jump to Challenge 01, or `/skip-to`.
   - If `planned`: offer to run `/build-chapter 1` right now so they can start playing immediately.

### Returning Player (Cross-Session Resume)
1. Read `.player/progress.yaml` (especially `checkpoint` and `review_queue`) and skim the latest entries in `.player/journal.md`.
2. **Check for an active mid-item `checkpoint`** (`checkpoint.item` and `checkpoint.sub_position` are non-empty):
   - Also read the active lesson/challenge file and any files listed in `checkpoint.workspace_files` so you have full ground truth without asking the player to repeat themselves. If the active item is a challenge, end the recap with where its task is written: the task section of the deliverable file, or the challenge file's path for a `chat` deliverable.
   - Give a **3-sentence max recap**: where they stopped (`sub_position`), what is already done (`partial_verify_passed` or `socratic_probes_done`), and the exact next micro-step (`open_question` or next section/probe).
   - **Never restart the lesson or challenge from scratch** unless the player asks to replay it.
   - If `review_queue` has due items, mention a quick 1-minute warm-up is optional, then ask: *"Resume right from `[sub_position]`, or do a quick 1-min `/review` first?"*
3. **If no active mid-item `checkpoint`** (between lessons/challenges/chapters):
   - Welcome them back briefly and recap their completed milestone.
   - If there are due review items, offer an optional 1-minute warm-up (`/review`).
   - Offer clear next choices:
     - Continue from where they left off (`/next`)
     - Quick review (`/review`)
     - View progress & playbook (`/progress`)
     - Jump ahead (`/skip-to <N>`)
     - Forge next planned chapter (`/build-chapter <N>`) if they finished all built chapters

$ARGUMENTS
