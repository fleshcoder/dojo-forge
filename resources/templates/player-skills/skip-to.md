---
name: skip-to
description: Jump ahead to a target chapter by passing skip-level diagnostic quizzes (>= 80%) on skipped chapters. Use when the user says "skip to", "跳到第 X 章", or "I already know this".
argument-hint: "<chapter-number>"
---

# Skip to Chapter $ARGUMENTS

## Step 1: Identify Skipped Chapters
Read `course.yaml` and `.player/progress.yaml`. Determine all uncompleted chapters before Chapter `$ARGUMENTS`.

## Step 2: Administer Skip-Level Quiz
For each skipped chapter:
1. If the chapter is `built`: read `curriculum/chXX-*/quiz.md` and present its 5 scenario questions (without showing answers). Grade with the same chapter's `answer-key.md` → Skip-Level Quiz Answers, read silently (no `answer-key.md` in an older chapter: see `engine/rules.md` → Files From an Older Version).
2. If the chapter is `planned`: read `BLUEPRINT.md` and `_research/` and construct 5 scenario-based diagnostic questions covering that chapter's core pitfalls and concepts.
3. Wait for the player's answers and grade fairly (threshold: **>= 80%**, i.e., 4/5).

### Passed (>= 80%)
- Update `.player/progress.yaml`: `status: skipped`, `skip_quiz_passed: true`, `quiz_score: "X/5"`.
- Briefly clarify any single missed question so no blind spot remains.

### Failed (< 80%)
- Explain the missed questions clearly and map each miss to the exact Lesson that covers it.
- Offer options: review those specific lessons first / retry the quiz / continue from current position.

## Step 3: Enter Target Chapter
- If target chapter is `built`: read its `README.md`, update `current_chapter`, and begin.
- If target chapter is `planned`: invoke `/build-chapter $ARGUMENTS` to forge it first, then begin.
