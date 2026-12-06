---
name: setup-skills-thing
description: Set up a project's local SKILLS_THING.md and domain glossary. Use when asked to set up skills-thing or configure the agents used by Council, Interrogate, or Why on this machine.
---

# Set up skills-thing

1. Find the root of the project the user is configuring. Use an explicit project path first, then the active project root provided by the harness. If neither is available, use the Git root of the working directory, or the working directory for a non-Git project. Use the project root even when this skill is installed elsewhere. Ask which project to configure if the target is ambiguous.
2. Run [the local setup script](scripts/setup_local.py) with Python 3.9 or later and the project root as its argument. It creates `<project-root>/.skills-thing/` and adds global Git ignore rules for the directory and both config spellings, `SKILLS-THING.md` and `SKILLS_THING.md`.
3. Find the project's domain glossary. If the root has a `GLOSSARY-MAP.md`, use that as the entry point. Otherwise reuse the root `GLOSSARY.md`, including an existing case variant. If neither exists, create a root `GLOSSARY.md` with a `# Glossary` title and a `## Language` section. Leave the section empty until the project has agreed on terms.
4. Read [the reference template](references/SKILLS_THING.md). Create `<project-root>/SKILLS_THING.md` from it if missing. Add or update the glossary link outside the YAML block so it points to the glossary entry point, using its actual filename. If the config already exists, preserve comments, unrelated content, and settings the user did not ask to change. Use the template's YAML block if the file needs one.
5. Apply any model choices the user supplied. When a choice is ambiguous, use the harness's delegation capabilities to resolve it. In T3 Code, use `orchestrator_capabilities` when available. Ask about any unresolved choices before recording them. Keep optional settings empty when the user has no preference.
6. Verify the written YAML against the template and check that the glossary link resolves. Report the config and glossary paths, the global Git ignore path or any setup error, active Council members, and any skill-specific overrides.
