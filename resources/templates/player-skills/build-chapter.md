---
name: build-chapter
description: Forge a planned chapter from BLUEPRINT.md into full lessons, challenges, independent verifiers/rubrics, and skip-quiz, dynamically tailored to the player's progress and Playbook. Use when the user says "build chapter N", "建立第 N 章", "生成下一章", or accepts forging the next chapter in /next.
argument-hint: "<chapter-number>"
---

# Forge Chapter $ARGUMENTS

You are forging Chapter `$ARGUMENTS` of **{{COURSE_TITLE}}** from `planned` into a complete, playable `built` chapter.

## Step 1: Load Blueprint, Research & Player Signals
Read:
- `course.yaml` and `BLUEPRINT.md` (find Chapter `$ARGUMENTS` specification)
- `_research/01-concept-map.md`, `_research/02-common-pitfalls.md`, `_research/03-real-world-scenarios.md`
- `engine/world.md` and `engine/validation.md`
- The previous built chapter's `README.md` (to honor its Cliffhanger and avoid repeating concepts)
- **Adaptive Personalization** (if files exist):
  - `.player/progress.yaml`: inspect `weak_spots`, `preferred_pace`, `narrative_preference`, and skipped chapters
  - `.player/playbook.md`: inspect how the player frames concepts and any personal real-world cases they care about
  - `.player/journal.md`: skim recent breakthroughs and blockers to tailor challenge difficulty and callbacks

If `BLUEPRINT.md` or `_research/` lacks enough depth for Chapter `$ARGUMENTS`, research and append findings to `_research/` before authoring.

## Step 2: Author Complete Chapter Files
Create `curriculum/chXX-<slug>/`:
1. `README.md`: Story/case opening (paying off the previous chapter's cliffhanger), learning outcomes, lesson/challenge table, skills unlocked, and cliffhanger to the next chapter.
2. `lessons/01-*.md` to `03-*.md`: Deep, clear explanations (Why → mental model + verified ASCII diagram or Tier 2/3 HTML visual → **in-world walkthrough using dojo cast** → **character-driven misconception `diff`** → **30-second in-character Micro-Check** → summary + optional footer Exam/Syllabus mapping). Follow the Anti-Skin Character Rule: NEVER drop characters after line 1. Adapt pacing to `preferred_pace`.
3. `challenges/01-*.md` to `03-*.md`:
   - Every challenge has complete YAML frontmatter (`id`, `verifier`, `archetype`, `octalysis_drives`, `verify_command` or `rubric_path`, `deliverable_path`).
   - Design an **interleaved `sequence`** in `course.yaml` (e.g., `lesson-01 → challenge-01 → lesson-02 → ...`) so the player practices immediately after learning instead of sitting through 3 straight lessons.
   - At least 1 challenge is Break-Investigate-Fix (`debug` / `spot-the-flaw`) rooted in `_research/02-common-pitfalls.md`.
   - At least 1 challenge provides CD3 open solution space or Bring Your Own Case.
   - Include 3 progressive `<details>` hints (direction → specific area → near-answer framework WITHOUT dumping full final answers).
   - If the player had `weak_spots` in earlier chapters, weave a natural callback into one challenge.
4. Independent Verifiers:
   - For `script` challenges: create per-challenge `verify-XX.sh` (or test file) + starter files. No resource/port collisions across challenges. NEVER print answers on `FAIL`.
   - For `rubric` / `socratic` challenges: create `challenges/rubrics/XX-rubric.md` with Binary Observable Checks, Red Flags, Edge-Case Probes (for `socratic`), and an optional CD7 Twist Probe.
5. `quiz.md`: 5 scenario-based skip-level questions (with explanations mapped to specific lessons) + 3–5 spaced-repetition Review Cards.

## Step 3: Self-QA Before Handoff
- Verify zero leftover placeholders (`{{...}}`) and consistent terminology/character names.
- Run `python3 engine/check_ascii_diagram.py --markdown` on the new chapter's `README.md` and `lessons/*.md` to confirm every ASCII diagram is aligned (including CJK double-width), uses `+ - | > < v ^`, and fits within 88 display columns. If a concept has >6 nodes or multi-step flow, add a self-contained HTML+SVG/animated visual in `curriculum/chXX-<slug>/visuals/`.
- For any `script` verifier: run a smoke test if environment allows to confirm it runs cleanly and fails on an unsolved state.
- For any `rubric` / `socratic` verifier: verify every criterion is binary/observable and has Red Flags.
- Update `course.yaml`: change Chapter `$ARGUMENTS` status from `planned` to `built`.

## Step 4: Announce & Invite
Briefly summarize what was forged for Chapter `$ARGUMENTS` (mentioning any personalization based on their Playbook or past weak spots) and ask if they want to dive into Lesson 01 or Challenge 01 right away.
