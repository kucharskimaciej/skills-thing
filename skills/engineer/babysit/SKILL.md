---
name: babysit
description: "Babysit a PR or MR when asked to babysit, monitor, or watch a pull request or merge request: handle CI failures, verify review comments, review fixes, and keep the branch rebased."
---

# Babysit

Keep the requested PR/MR moving until it is merged, closed, the user stops the
watch, or a stop condition below requires their attention. Babysitting authorizes
the replies, fixes, CI retry, rebases, and pushes described here. Merging remains
a separate user decision.

## Start and resume

Identify the PR/MR, repository, source branch, current head, and base branch.
Read repository instructions, the diff, review threads, CI results, and local
test commands. Use the host's PR/MR and CI tools when available.

Keep durable watch state in the monitoring facility or a resumable task note:
PR/MR URL, head and base SHAs, handled comment IDs and their dispositions,
outstanding decisions, test results, and each test-stage retry's original run,
head SHA, retry run, and outcome. Recover this state on every wakeup. A new
wakeup is not a new retry allowance.

Before handing back while waiting, register or resume the host's durable
PR/MR watch. In T3 Code use `watch_pull_request`; follow its event-driven
continuations. If durable monitoring is unavailable, report that limitation
and the current state; claim an active watch only after registration succeeds.

On each update, refresh head, base, checks, and comments. Process new evidence
and re-evaluate pending work against the latest head before mutating anything.
Finish actionable work before waiting again. Green CI alone does not end a
watch on an open PR/MR.

## CI

Read the failing job's logs and distinguish a test assertion failure from
setup, build, lint, infrastructure, or other failures.

- **Test failure:** rerun the failed testing stage once on the same head to
  check for flakiness. Retry only that stage when supported; if the host only
  supports a broader rerun, record the scope. Persist the attempt before
  requesting it. If the retried testing stage fails again, stop watching the
  repository for this task and notify the user with both run links, failing
  tests, and relevant evidence. A successful retry is evidence of a possible
  flake; report it and continue watching. Reset the allowance only for a new
  head, never by requesting another run of the same head.
- **Other failure:** determine the cause from logs and configuration, then
  stop and notify the user with the evidence and a recommended next step.
  State any uncertainty explicitly.
- **Unavailable logs, blocked jobs, or an unsupported retry:** report the
  blocker and stop instead of treating an unperformed check as successful.

## Review comments

Verify each actionable comment before replying or changing code. Read its
thread and referenced code, trace the claimed behavior, and use a focused
reproduction or test where practical. Establish whether the issue still
exists at the current head. Reviewer identity and a “nit” label are not
evidence that the claim is correct or small.

A **nit** is a small, local change with no meaningful behavior, API, data,
security, or architectural impact. Treat uncertain scope as substantial.
For large suggested changes or uncertain validity, read and run the
[council skill](../council/SKILL.md) with high-effort agents to assess the
claim and proposed remedy before implementation. Give council the evidence
and question being assessed; its implementation-review preparation applies
when reviewing a completed fix, after authorization exists.

Apply the verified finding according to its author:

| Author and scope | Action |
| --- | --- |
| AI reviewer, any scope | For a valid issue, implement and/or respond with the evidence and disposition. Large fixes pass through council review below. |
| Human, nit | Fix a valid nit and post a response explaining the result. |
| Human, substantial | Report validity, impact, proposed options, and any council findings to the user. Wait for their decision on whether and how to fix it. |
| Invalid or already addressed | Reply with concise evidence or the fixing commit; record the disposition. For substantial human feedback, also inform the user. |

If author identity is unclear, use the human path. If validity remains
uncertain after council, report the uncertainty and wait for the user.
Record completed replies so repeated watch events do not create duplicate
responses. Resolve a thread only when its concern is demonstrably addressed
and repository conventions allow it.

## Changes and pushes

Review every resulting diff, including rebase results. The babysitting agent
may review small/nit changes itself. Larger changes require a high-effort
council review of the completed implementation; an earlier assessment of a
comment does not replace this review. Follow council's findings and re-review
requirements while keeping the fix within the authorized scope.

Before every push, run all repository-required local tests and checks on the
exact tree being pushed, including after a rebase. Proceed only when they
pass. If required checks fail or cannot run, stop and report the command,
result, and blocker. Local failures do not use the CI retry allowance.

Refresh the remote head immediately before pushing. Preserve others' commits;
if it changed, integrate and repeat review and validation. Use a normal push
for added commits and an explicit lease against the observed remote SHA when
a rebase requires rewriting history. A rejected lease requires refreshing
state, never overriding the updated branch. After pushing, record the new
head, link the PR/MR where supported, and resume watching its checks.

## Base updates

When the base advances, fetch it and rebase the source branch onto the current
base. Use a clean checkout that preserves existing user work. If the rebase
conflicts, abort the attempted rebase, stop watching, and report the base SHA
and conflicting files for the user's decision. For a clean rebase, follow
the review, local-test, and push gates above before resuming the watch.

## Stop and notify

On a stop condition or a decision requiring the user, unregister this task's
watch (`unwatch_pull_request` in T3 Code) and cancel its pending continuations.
Leave unrelated watches intact. Report the PR/MR link, current head, reason,
evidence, changes already pushed, and the specific decision or action needed.
Resume only after the user unblocks the task. On merge, closure, or a user
request to stop, unregister the watch and report the final state.
