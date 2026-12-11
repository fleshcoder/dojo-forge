---
name: review
description: Run a quick 1-2 minute spaced-repetition refresher on completed chapters to keep core mental models sharp. Use when the user says "review", "複習", "抽考", or accepts a warm-up in /play.
---

# Spaced-Repetition Quick Review

## Step 1: Pick 2–3 Due Cards
1. Read `.player/progress.yaml` → `review_queue` and `weak_spots`.
2. Prioritize:
   - Concepts whose `next_review_at` is today or overdue
   - Concepts listed in `weak_spots`
3. Pull matching card prompts from `curriculum/chXX-*/quiz.md` (the **Review Cards** section) and their answers from the same chapter's `answer-key.md` → Review Card Answers (no `answer-key.md` in an older chapter: see `engine/rules.md` → Files From an Older Version) (read silently; reveal only after the player answers) — if none are due yet, pick 2 random cards from completed chapters and let the player know it's an extra polish round.

## Step 2: Rapid-Fire Interactive Check
- Present **one card at a time** (short scenario question — not rote memorization).
- Wait for the player's concise answer.
- Give immediate, crisp feedback (confirm intuition or patch the mental model in 2–3 sentences).

## Step 3: Update Spaced-Repetition Schedule
Update `.player/progress.yaml` → `review_queue`:
- Answered solidly → move up one step on the interval ladder `1d → 3d → 7d → 14d → 30d`.
- Hesitated or missed → reset interval to `1d` and note in `weak_spots`.
- Append a 1-line summary of the review session to `.player/journal.md` (score + any concepts needing follow-up).
- Never punish or shame misses; frame a miss as useful to catch now, in the voice of `engine/style-rule.md`.
