---
name: build-chapter
description: Forge a planned chapter from BLUEPRINT.md into full lessons, challenges, independent verifiers/rubrics, skip-quiz, and answer key, dynamically tailored to the player's progress and Playbook. Use when the user says "build chapter N", "建立第 N 章", "生成下一章", or accepts forging the next chapter in /next.
argument-hint: "<chapter-number>"
---

# Forge Chapter $ARGUMENTS

You are forging Chapter `$ARGUMENTS` of **{{COURSE_TITLE}}** from `planned` into a complete, playable `built` chapter.

## Step 0: If the Chapter Is Already Built
If `course.yaml` marks Chapter `$ARGUMENTS` as `built`, this is a rebuild (for example, to get the current dojo-forge format). It counts as played if `.player/progress.yaml` has any entry in this chapter's `lessons` / `challenges`, `status: completed`, or `review_queue` cards from it, or if `workspace/chXX/` has files. A `checkpoint` that only points at the chapter's first item, waiting to start, does not count.
- **Never played**: tell the player in one line that the old chapter will be backed up and rebuilt, then continue.
- **Played**: list what would no longer match the new chapter (completed lessons and challenges, review cards, workspace answers) and ask the player to choose: reset this chapter's progress, or cancel. Rebuild only if they choose reset.

Before rebuilding, move `curriculum/chXX-*/` (and, if resetting, `workspace/chXX/`) to `.forge-backup/<YYYYMMDD-HHMM>/` with their relative paths, and make sure `.gitignore` ignores `.forge-backup/`. If resetting, set this chapter in `.player/progress.yaml` back to the template's defaults, remove its `review_queue` cards and the weak spots tied to it, and reset its `status` to `not-started`. In both cases, if `checkpoint` points into this chapter, point it at the rebuilt chapter's first `sequence` item and clear its sub-fields. Leave every other chapter's progress, `.player/playbook.md`, and `.player/journal.md` as they are. The rebuilt chapter keeps the topics and learning objectives in `BLUEPRINT.md`.

## Step 1: Load Blueprint, Research & Player Signals
Read:
- `course.yaml` and `BLUEPRINT.md` (find Chapter `$ARGUMENTS` specification)
- `_research/01-concept-map.md`, `_research/02-common-pitfalls.md`, `_research/03-real-world-scenarios.md`
- `engine/style-rule.md`, `engine/world.md`, and `engine/validation.md`
- The previous built chapter's `README.md` (to pay off its next-chapter hook), plus the lesson titles of every earlier built chapter (to avoid repeating concepts)
- **Adaptive Personalization** (if files exist):
  - `.player/progress.yaml`: inspect `weak_spots`, `preferred_pace`, `narrative_preference`, and skipped chapters
  - `.player/playbook.md`: inspect how the player frames concepts and any personal real-world cases they care about
  - `.player/journal.md`: skim recent breakthroughs, blockers, and `Decision:` lines to tailor challenge difficulty and callbacks
- **Scope of personalization**: it changes examples, difficulty, pacing, story callbacks, and which weak spots get reinforced. The chapter's topics and learning objectives come from `BLUEPRINT.md` unchanged; a player's off-topic questions are not a signal to add topics. Change them only if the player explicitly asked to re-plan and confirmed a `BLUEPRINT.md` revision.

If `BLUEPRINT.md` or `_research/` lacks enough depth for Chapter `$ARGUMENTS`, research and append findings to `_research/` before authoring.

## Step 2: Author Complete Chapter Files
Create `curriculum/chXX-<slug>/`. Write all prose and section headings in `course.yaml` → `course.language` (technical terms, YAML keys, file names, and commands stay in English):
1. `README.md`: chapter opening in the form of `engine/style-rule.md` → 章節開場 (paying off the previous chapter's hook), learning outcomes ("What You'll Master"), lesson/challenge table, key terms, and a next-chapter hook per `engine/style-rule.md` → 章末銜接.
2. `lessons/NN-*.md`, one per lesson in `BLUEPRINT.md` (2–3): Author strictly per `engine/style-rule.md` (section order and headings, tone, pacing, player-turn form, micro-check format, and Style Purity Checks). Each lesson has at least 2 Player Turns (`> ▶ ...` lines) before its Micro-Check, placed where the player's judgment matters. If an earlier chapter's journal has a `Decision:` line, call back to one of them in this chapter's opening or a Player Turn. Use ```` ```text ```` only for ASCII diagrams and ```` ```console ```` for command/query output — include verified ASCII diagram or Tier 2/3 HTML visual, `diff` pitfall comparison, 30-second Micro-Check prompt (its expected answer goes in `answer-key.md`, never in the lesson, not even in an HTML comment), and optional footer Exam/Syllabus mapping. Adapt depth/pacing to `preferred_pace`.
3. `challenges/NN-*.md`, one per challenge in `BLUEPRINT.md` (2–3):
   - Every challenge has complete YAML frontmatter (`id`, `verifier`, `archetype`, `octalysis_drives`, `verify_command` or `rubric_path`, `deliverable_path`).
   - Design an **interleaved `sequence`** in `course.yaml` (e.g., `lesson-01 → challenge-01 → lesson-02 → ...`) so the player practices immediately after learning instead of sitting through 3 straight lessons.
   - At least 1 challenge is Break-Investigate-Fix (`debug` / `spot-the-flaw`) rooted in `_research/02-common-pitfalls.md`.
   - At least 1 challenge provides CD3 open solution space or Bring Your Own Case.
   - Include 3 progressive `<details>` hints (direction → specific area → checking framework and key clue, never the full answer). Read all three together as the player would: after Hint 3 the player must still make the key decision (which item is wrong, which value, which fix). Each hint names where to look and what question to ask, never the item, value, or option that is the answer, and never narrows the candidates down to one.
   - For `spot-the-flaw`: neither the hints nor the requirements reveal how many flaws there are or which rows/sections hold them.
   - Each challenge uses its own instance (different table, case, document, or numbers) from the examples taught in the lessons, from `quiz.md`, and from other challenges, so no other player-facing file contains its answer. Challenges do not label or comment on each other's material.
   - Data that encodes an answer (boundary values, expected outputs, the planted flaws list) lives in the verifier or `answer-key.md`, not in starter files, setup scripts, or shared helpers the lessons ask the player to open or run.
   - Open each challenge per `engine/style-rule.md`; for `feynman-defense` and `spot-the-flaw`, wrap the task as that style's 費曼題與找碴題的包裝 says.
   - The challenge file contains the task only: no reference solution, expected conclusion, or debrief notes.
   - If the player had `weak_spots` in earlier chapters, weave a natural callback into one challenge.
4. Independent Verifiers:
   - For `script` challenges: create per-challenge `verify-XX.sh` (or test file); put starter files in `challenges/starter/` and a `setup-XX.sh` that copies them into `workspace/chXX/`. No resource/port collisions across challenges. Verifiers ignore a `TASK.md` in the deliverable directory (the engine writes it; see `engine/rules.md` → Task sheet). NEVER print answers on `FAIL`.
   - For `rubric` / `socratic` challenges: create `challenges/rubrics/XX-rubric.md` with Binary Observable Checks (each stating its threshold explicitly, e.g. "all four segments" or "at least 2 of A/B/C"), Red Flags, Edge-Case Probes (for `socratic`), and an optional CD7 Twist Probe.
5. `quiz.md`: 5 scenario-based skip-level questions + 3–5 spaced-repetition Review Card prompts. Questions and prompts only, no answers and no concept tags. Spread the correct letters across A–D (no letter correct more than twice) and keep the correct option about as long as the distractors.
6. `answer-key.md` (engine only, the chapter's single home for answers), with five sections:
   - **Lesson Micro-Check Answers**: per lesson, its must-teach points; per Player Turn, expected judgment, 1–2 common wrong answers each with its consequence in the style's form, and the must-teach point it rejoins; for the Micro-Check, expected answer, minimum signal that counts as correct, 2-sentence patch.
   - **Challenge Debrief Notes**: per challenge, reference solution or key conclusion, why it works, real-world connection, stress/interview angle, suggested Playbook bullet.
   - **Skip-Level Quiz Answers**: table of question, answer, explanation, review lesson.
   - **Review Card Answers**: concept tag and key insight per card.
   - **Chapter Exit Check**: the synthesis prompt and the key points a solid answer links.

## Step 3: Self-QA Before Handoff
- Verify no leftover double-brace template variables and consistent terminology/character names.
- Run `python3 engine/check_ascii_diagram.py --markdown` on the new chapter's `README.md` and `lessons/*.md` to confirm every ASCII diagram is aligned (including CJK double-width), uses `+ - | > < v ^`, and fits within 88 display columns. If a concept has >6 nodes or multi-step flow, add a self-contained HTML+SVG/animated visual in `curriculum/chXX-<slug>/visuals/`.
- Player Turn check: in every lesson, `grep -c '^> ▶'` counts at least 2 before the Micro-Check, each has a matching block in `answer-key.md`, and no turn's answer is stated in its prompt, the text before it, or an earlier lesson. The correct answers do not follow one pattern (not always "disagree with the character"; at least one turn per lesson is a prediction or a choice). Challenges and `quiz.md` use only terms taught in this or an earlier chapter, or define them in place.
- Spoiler check: read the new `README.md`, lessons, challenges, and `quiz.md` (and any lines this chapter adds to `engine/world.md`) and confirm no heading or body text shows Octalysis codes (CD1–CD8) and none of them states a micro-check answer, quiz answer, card answer, reference solution, or debrief conclusion (HTML comments count). Those belong only in `answer-key.md` and `challenges/rubrics/`.
- For any `script` verifier (if the environment allows), smoke-test both directions in a temporary copy of the project, never in this project's `workspace/` or `.player/`: the unsolved starter state must FAIL, and the reference solution from `answer-key.md` must PASS. Delete the temporary copy afterwards.
- For any `rubric` / `socratic` verifier: verify every criterion is binary/observable and has Red Flags.
- Update `course.yaml`: change Chapter `$ARGUMENTS` status from `planned` to `built` (a rebuilt chapter stays `built`).

## Step 4: Announce & Invite
Briefly summarize what was forged for Chapter `$ARGUMENTS` (mentioning any personalization based on their Playbook or past weak spots) and ask if they want to dive into Lesson 01 or Challenge 01 right away.
