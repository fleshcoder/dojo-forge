---
name: next
description: Advance to the next lesson, challenge, or chapter in the dojo. Automatically offers to forge the next chapter if it is still planned. Use when the user says "next", "continue", "下一關", "繼續", "what's next".
---

# Navigate to Next Item

## Step 1: Read State
Read `.player/progress.yaml`, `course.yaml`, and `engine/rules.md`.

## Step 2: Determine Next Target
1. Within the current chapter:
   - **Follow `course.yaml` → chapter `sequence`** (interleaved by default, e.g., `lesson-01 → challenge-01 → lesson-02 → challenge-02 → lesson-03 → challenge-03`). Pick the first item in `sequence` not yet recorded in `.player/progress.yaml`'s completed `lessons` / `challenges` for this chapter.
   - *(Fallback if `sequence` is omitted: alternate unfinished `lesson-XX` and `challenge-XX` where dependencies allow, rather than forcing all lessons before the first challenge.)*
   - Load `lesson-*` in **Teaching Mode** (ending with its 30-second in-character Micro-Check) and `challenge-*` in **Challenge Mode**.
   - Once all core items in `sequence` are done:
     - If `exit_check_passed` is still `false` → run the **Chapter Exit Check** (`engine/rules.md`: 1 cross-lesson synthesis prompt if independent, or 2 targeted transfer questions from `quiz.md` if `scaffolded_challenges` / `weak_spots` exist).
     - If an optional CD6 Bonus Challenge exists and hasn't been offered → briefly offer the Bonus Challenge or moving to the next chapter.
2. Moving to the next chapter:
   - Ensure current chapter is marked `completed` in `.player/progress.yaml` and its review cards are scheduled in `review_queue`.
   - Deliver the current chapter's Cliffhanger (`curriculum/chXX-*/README.md`).
   - Check the next chapter's status in `course.yaml`:
     - **`built`**: Read its `README.md`, deliver the opening hook, update `current_chapter` in `.player/progress.yaml`, and ask if they want Lesson 01 or Challenge 01.
     - **`planned`**: Tell the player the next chapter is planned in `BLUEPRINT.md` and ask: *"Want me to forge Chapter N right now? I'll tailor it to your progress and Playbook from earlier chapters."* If yes, invoke `/build-chapter <N>`.
   - **Final chapter completed**: Deliver the graduation recap, highlight the finished `.player/playbook.md`, and suggest real-world ways to apply what they built.

## Step 3: Update Progress
Update `.player/progress.yaml` to reflect the newly active lesson or challenge, and reset `checkpoint` to point to the start of this new item (clearing previous `socratic_probes_done`, `partial_verify_*`, and `open_question`).
