---
name: pause
description: Save an exact mid-session checkpoint so you can stop now and resume seamlessly in a brand-new session without repeating completed sections, passed checks, or answered probes. Use when the user says "/pause", "先到這裡", "暫停", "休息", "換個 session", "save my place", or "stop for now".
---

# Pause & Save Cross-Session Checkpoint

Capture the exact current learning state so a new session can pick up right where you stopped.

## Step 1: Write Exact Checkpoint to `.player/progress.yaml`
Update the `checkpoint` block in `.player/progress.yaml` with:
- `updated_at`: current date/time (`YYYY-MM-DD HH:MM`)
- `mode`: `teaching` | `challenge` | `guided` | `socratic-probe` | `review`
- `chapter`: active chapter ID
- `item`: active lesson or challenge (e.g., `lesson-02`, `challenge-01`)
- `sub_position`: concrete stopping point (e.g., `"Finished the mental-model section + ASCII diagram; next up: the misconception diff"` or `"Working on Check 3 of Challenge 02"`)
- `socratic_probes_done`: list of probe numbers already answered (if in `socratic` mode)
- `socratic_quotes`: the player's verbatim key sentence(s) for each answered probe, so grading in a new session can still quote evidence
- `partial_verify_passed`: list of criteria already passed (if partially verified)
- `partial_verify_remaining`: list of remaining gaps (without leaking answers)
- `workspace_files`: paths of any files the player was editing in `workspace/`
- `open_question`: any unresolved question or immediate next action the player planned

## Step 2: Log Pause Entry in `.player/journal.md`
Append a 1-line `[PAUSE]` entry under today's `## YYYY-MM-DD` heading noting the exact stopping point and immediate next step.

## Step 3: Show Compact Handoff Card
Output a short confirmation card (in the player's language):

```text
=== Checkpoint Saved ===
Position : <chapter> / <item>
Stopped  : <sub_position>
Next step: <immediate next action>

Open a new session anytime and type /play (or "繼續") to resume right here.
```

Keep it concise and in the voice of `engine/style-rule.md` — do not lecture or add new material once they asked to pause.
