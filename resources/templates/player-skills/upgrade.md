---
name: upgrade
description: Upgrade this dojo's engine, style rule, player commands, and entrypoints to the latest installed dojo-forge, without touching progress, answers, or built chapters. Use when the user says "upgrade", "更新道場", "升級道場", or "套用新版 dojo-forge".
---

# Upgrade This Dojo

The upgrade procedure lives in the dojo-forge skill itself, because it needs dojo-forge's templates. This command only finds it and hands over.

## Step 1: Find dojo-forge
Look for the first of these that contains `SKILL.md` and `VERSION`:
- `~/.claude/skills/dojo-forge/`
- `~/.agents/skills/dojo-forge/`
- `.claude/skills/dojo-forge/` or `.agents/skills/dojo-forge/` in this project

If none exists, tell the player to install it (`npx skills add fleshcoder/dojo-forge -g`) and stop.

## Step 2: Compare Versions
Read dojo-forge's `VERSION` and this dojo's `course.yaml` → `course.forge_version` (missing means older than 1.1.0).
- Same version: say the dojo is already up to date and stop.
- Older: tell the player both versions in one line, then continue.

## Step 3: Run the Upgrade
Read dojo-forge's `references/upgrade-existing-dojo.md` and follow it exactly, with dojo-forge's directory as the template source and this project as the dojo. It asks the player to confirm the plan before changing anything.
