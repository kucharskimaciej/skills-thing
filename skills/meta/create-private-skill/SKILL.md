---
name: create-private-skill
description: Create or update a skill inside the current project and keep its entire folder out of Git. Use when asked for a local, private, or untracked project skill.
---

# Create a private project skill

1. Use the project the user named. Otherwise use the current Git root, including the current worktree, or the active project directory when there is no Git repo. Use a lowercase hyphenated skill name and verify that each destination resolves inside the project.
2. Use the requested harness or default to the active one. Put the skill in `.claude/skills/<name>/` for Claude Code, `.agents/skills/<name>/` for Codex, or `.cursor/skills/<name>/` for Cursor. Codex and Cursor can share `.agents/skills/`. For multiple targets, apply the following steps to each discovery directory and keep the instructions and supporting files in sync.
3. Before writing in a Git repo, run `git ls-files -- <skill-directory>` from the root with the root-relative path. If it lists anything, preserve the tracked files and report the collision. Use a distinct name if the user left naming open.
4. Create a `.gitignore` inside the skill directory before writing the skill. Put `*` on its own line. This ignores the `.gitignore` itself, `SKILL.md`, and all supporting files. If the file exists, preserve its entries and add `*` as the final rule if needed. Verify separately with `git check-ignore -q -- <skill-directory>/.gitignore` and `git check-ignore -q -- <skill-directory>/SKILL.md` before writing the skill in a Git repo.
5. Write `SKILL.md` with `name` and `description` frontmatter, and keep scripts, references, and assets inside the skill directory. Apply the available authoring guidance.
6. Validate the finished skill with the harness's validator or skill listing when available. In a Git repo, confirm that `git ls-files -- <skill-directory>` and `git ls-files --others --exclude-standard -- <skill-directory>` both return no paths. Report the skill path and its invocation, such as `/<name>` in Claude Code or `$<name>` in Codex.
