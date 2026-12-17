---
name: dothething
description: Run the full engineering workflow when asked to use dothething with a Jira issue or written task. Carry the task through planning, implementation, review, merge request creation, and babysitting.
---

# Do the thing

Use `/dothething QD-1670`, `/dothething <Jira issue URL>`, or `/dothething <written task>`. The invocation requests the full workflow, including delegating planning and review, publishing the reviewed change, and babysitting it. Continue between stages unless a decision or tool failure blocks the work. Merging requires separate authorization.

Read and apply the linked skills at the stage that calls for them. Resolve the links from this skill's source directory, following an installation link back to its target if needed. If installed as a standalone copy, look up the named companion skills in the active skill roots. Report any required skill that is missing.

## 1. Resolve and size the task

For a Jira key or URL, fetch the issue, acceptance criteria, and clarifications that affect scope. In T3 Code, try `read_issue` with the key or URL, then use an available authenticated Jira connector or API if needed. For a bare key, use a configured Jira site or tracker binding and verify the result belongs to Jira. If you cannot resolve the issue, ask for the full Jira URL or issue text, as appropriate to the blocker. Link the issue to the thread when supported. For a written task, use the prompt as the spec and incorporate any referenced requirements.

Confirm the target repository and base from the task and project context. Check the working tree and preserve unrelated edits. State the rough size and why. Use **small** for a local change with clear existing contracts, **medium** for changes spanning multiple parts or affecting shared behavior, and **hard** for broad, uncertain, or high-impact changes. Size by uncertainty and consequences as well as diff size.

For medium and hard tasks, run [blast-radius](../../engineer/blast-radius/SKILL.md) before implementation. Apply it to the likely change and current code. Trace affected callers, contracts, and downstream behavior. Probe the assumptions you can test on the current code and carry the rest into the plan as checks for the implemented change. Fold any council review called for here into the planning round below.

## 2. Agree on a plan with Council

Run [Council](../../engineer/council/SKILL.md) for every size. Give each delegate the spec, likely change, and any blast-radius evidence. Ask each for a plan, alternatives that reduce disruption, likely side effects, and concrete checks. Reconcile findings with the code and get agreement on the selected approach and handling of material risks before editing. Bring any disagreement about scope or material risk that Council cannot resolve to the user.

Share the agreed plan in commentary with the behavior it will change, the downstream effects to check, and a rough range for handwritten lines added plus deleted, including tests. Call out generated churn separately. Use the project's or user's review-size limit when available. Otherwise warn when the estimate could reach 400 changed handwritten lines, or when the diff would be hard to review as a single unit. Suggest independently reviewable slices and their order. Treat this as a warning and continue with the agreed scope unless splitting requires a decision about what to deliver.

## 3. Implement and interrogate

Implement the agreed plan on the intended feature branch and run the relevant repository checks. If new evidence materially changes the plan or exposes a new blast radius, revisit the affected planning decisions before continuing. If the task is already satisfied, verify the existing behavior and use its open change request if there is one. When there is no change to publish or babysit, report the evidence and finish.

Run [Interrogate](../../engineer/interrogate/skill.md) on the actual change before publishing it. Pin the intended base and exact snapshot, including in-scope untracked work. Give reviewers the original spec, agreed plan, and side-effect checks. Use Interrogate's roster selection. If there are no named, configured, or standing Interrogate reviewers, use the Council members who planned the change as the default roster.

Require evidence on all three review questions:

- **Code quality.** Does the diff follow repository standards and fit the existing code? Cite the relevant code and standard for each finding.
- **Spec and plan.** Which acceptance criteria or agreed decisions are missing, wrong, or exceeded? Trace each criterion to the implementation and its verification.
- **Side effects.** What existing behavior could the actual diff disturb? Revisit the planning risks, check for newly affected callers and contracts, and run a focused regression probe for the most consequential assumption. Compare with the base when needed to establish a regression.

Verify findings as the lead reviewer. Fix valid in-scope findings outside the read-only review pass, rerun affected checks, and have reviewers check the corrected snapshot. Before publishing, confirm that material findings are resolved and required checks pass. Surface any material uncertainty that needs a user decision. Compare actual lines added plus deleted with the estimate. Raise the same warning and split suggestion if the actual diff newly crosses the review-size limit.

## 4. Publish and babysit

Commit and push the verified change according to repository conventions. Check for an existing MR or PR for the source and target branches before creating one. Use the repository template and host tools, include the issue reference and verification evidence, and link the MR or PR in the active thread where supported. Follow Council's reporting rules for private deliberations.

Start [babysit](../babysit/SKILL.md) on the published request in the same run. Handle actionable feedback and CI results, then register the durable watch. In T3 Code, use `watch_pull_request` with `until: "merged"` for the initial watch and end the turn after registration. On a watch wakeup, resume babysitting from the existing MR or PR and prior state. Follow babysit's stop conditions and human review decision points.

Report the MR or PR link, validation, and confirmed watch status or the specific blocker. Keep the issue, plan, reviewed revision, and watch state available for resumption. If resuming after a blocker, start with the unfinished stage and verify its inputs are still current.
