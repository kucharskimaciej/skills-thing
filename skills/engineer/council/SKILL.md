---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation; do not defer known
fixes until reviews return. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Bring in delegates to help with the user's request, usually for review or
feedback. Select the roster in this order:

1. Members explicitly named by the user for this run.
2. `council.members` in the YAML block of the project's `SKILLS_THING.md`, if nonempty.
3. Members named in the user's standing instructions, if any.
4. Three flagship models from different providers, such as Claude Opus, GPT Sol, and Gemini Pro.

Read config from the root of the project being reviewed, before preparing any
delegate workspaces. Prefer an explicit project path or the harness's project
root. Otherwise use the Git root of the working directory, or the working
directory for a non-Git project. If the relevant settings are invalid or the
file is unreadable, report the issue before using any fallback.

An explicit or configured roster can contain one or more members from any
provider. Resolve each member by `agent` or `model` with optional `provider`.
Use the selected member's `effort` when supplied. Otherwise use high effort
when supported, or the harness default.
In T3 Code, use `orchestrator_capabilities` to resolve the roster, then
`delegate_task` to start one delegate per member in parallel. Elsewhere, use
the harness's subagent tools. If a selected member or requested setting is
unavailable, report it and ask before proceeding with fewer delegates. If
none can run, report the blocker. Apply the same availability check when a
delegate fails to start. Use only the selected members.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

For a code review, ask each delegate for a score out of 10.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Sol | 8/10 | 10/10 |
| Gemini Pro | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

If you agree with their recommendations, make the changes and request a fresh
review after. Continue this process until all delegates are satisfied with the
outcome.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
