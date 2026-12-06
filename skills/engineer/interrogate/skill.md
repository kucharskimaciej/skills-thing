---
name: interrogate
description: Trigger this if the user asks to `interrogate` or `adversarial review`
---

# Interrogate

Find concrete failures in a change or design. The lead reviewer owns the scope, reproduces the delegates' findings, and reports the evidence. Leave the reviewed implementation and PR unchanged.

## 1. Confirm the reviewers

Use the reviewers the user names in the request. Otherwise read the YAML block of the project's root `SKILLS_THING.md` and use `interrogate.reviewers`, then `council.members` if the first list is absent or empty. Use the explicit project path or the harness's project root when available. Otherwise use the Git root of the working directory, or the working directory for a non-Git project. Read config from the reviewed project before creating disposable workspaces. Report invalid settings or an unreadable config before using any fallback. If neither list is configured, use the reviewers from the user's standing instructions or ask once which agents or models to use.

Accept any number of reviewers. Resolve each by `agent` or `model` with optional `provider`. Honor each reviewer's optional `effort` and `focus`. Use the harness default effort when omitted. Use the parent model only when the user explicitly requests it.

Example invocation

> Interrogate my working tree against main. Use Claude Opus for edge cases and GPT Sol at high effort for data consistency.

In T3 Code, use `orchestrator_capabilities` to resolve the requested agents or provider/model pairs and `delegate_task` to start one task per reviewer. In other harnesses, use their subagent tools and supported model selectors. Confirm that each selection maps to an actual capability. Report unavailable reviewers or unsupported requested settings. Continue with the available requested reviewers unless the user required the full roster. If none can run, report the blocker before reviewing. Use only the agents the user selected.

## 2. Pin the review scope

Use the user's requested scope. For a PR, use its base and head. For a local branch, confirm its intended base branch, then review from the merge base through the current working tree, including staged and unstaged changes and in-scope untracked source files. Ask for a base only if it cannot be determined from the available context. For a design, pin the version of the proposal and any code needed to probe it.

Write down the exact base and head commits or design revision and the expected behavior. Derive the intent from the request, spec, PR description, or commits. Record the source for each expectation so reviewers can cite it. Ask a focused question only when the missing intent changes what counts as a failure. Put the scope, intent, sources, and applicable checks in the brief every reviewer gets.

## 3. Run independent reviews

Use a separate disposable workspace per reviewer and a clean copy for verification. For Git, use detached worktrees at the pinned head when available. To include local edits, capture the tracked changes against that head with `git diff --binary HEAD`, apply the same patch in each worktree, and copy only the explicitly identified, in-scope untracked files. Verify that each copy matches the scoped snapshot before delegating. An isolated copy is an alternative when worktrees are unavailable. Share a snapshot read-only if the harness cannot isolate reviewers, and reserve any checks that write files or start services for the lead reviewer. Keep temporary repros and test data away from the original checkout. Use isolated fixtures and instances for checks that change state.

Start the resolved reviewers in parallel when supported. Give each the same scope and expected behavior, plus their requested focus. Collect first-pass reports independently.

> Find a concrete case where this change breaks the stated intent. Check for unintended behavior introduced by the change even when the requested feature works, such as a new default that changes behavior for existing callers. Exercise the real code with a focused test, local repro, or diagnostic command. For a design, run a small prototype or probe the part of the current implementation the proposal depends on. Return the affected file and line, exact command, setup and input, relevant output, expected behavior, the specific requirement or instruction that establishes it, impact, and any temporary repro needed to rerun it. If you found nothing reproducible, say so. Leave implementation files unchanged.

## 4. Reproduce and report

Read any contributed repro before running it. Independently rerun each candidate against the pinned snapshot. Keep a finding only if the cited source supports the expected behavior and the observed result contradicts it. When a finding claims a regression and the baseline is runnable, run the same check on the base to establish whether the change introduced it. Deduplicate by root cause and retain credit for each reviewer who found it. Findings stand on evidence from the run, regardless of reviewer agreement.

Report the intent, reviewed scope, and actual reviewer roster. List verified findings in impact order, with the affected location, command, relevant output, expected behavior and its source, and reviewer names. Say **No verified findings** if none survive. Briefly identify unavailable reviewers, checks blocked by the environment, and candidates you could not reproduce. Preserve any repro needed to rerun a reported finding. Clean up temporary workspaces you created once the evidence is captured.
