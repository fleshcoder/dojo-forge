---
name: progress
description: Show the player's dojo progress, skills unlocked, Playbook status, chapter build status, and rusty concepts due for review. Use when the user asks "progress", "status", "進度", "我學到哪了".
---

# Show Dojo Progress

Read `course.yaml`, `.player/progress.yaml`, and `.player/playbook.md` (count sections/entries), then display a clean ASCII dashboard:

```text
=== {{COURSE_TITLE}} — Dojo Progress ===

Ch01: <Title>                                [COMPLETED]
      Lessons: 3/3  |  Challenges: 3/3  |  Skills: <skill1>, <skill2>
Ch02: <Title>                                [IN PROGRESS] <-- You are here
      Lessons: 2/3  |  Challenges: 1/3
      Next up: Lesson 03 - <Title>
Ch03: <Title>                                [BUILT - NOT STARTED]
Ch04: <Title>                                [PLANNED - ready to forge]
...

Personal Playbook (.player/playbook.md): X notes captured
Review Queue: Y concept(s) ready for a 1-min refresher (/review)
Started: <date>
```

After showing progress, offer concise options:
- Continue where they left off (`/next`)
- Run a quick refresher (`/review`) if `Y > 0`
- Skip ahead (`/skip-to <N>`)
- Forge the next planned chapter (`/build-chapter <N>`)
