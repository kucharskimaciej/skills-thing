---
name: diagnose-bugs
description: Diagnose a reported bug, flaky test, or performance regression. Build a repeatable check for the symptom, trace failures across components, and verify any fix against the original scenario.
---

# Diagnose bugs

Define the observed symptom and the expected behavior. Capture the smallest useful evidence from the original failure, such as the error, failing assertion, or timing. Preserve the revision, input, and environment needed to rerun it. Redact secrets and sensitive payloads from logs and reports.

## Build a check that catches the symptom

- Start with the narrowest runnable check that reaches the failing path. Use the existing test or command if it works. Otherwise replay a capture, drive the relevant API or UI, or build a small harness. Run it on the unchanged code and record the command and result. Shrink the setup one variable at a time while the check can still catch the failure.
- For a flake, record failures and total runs. Use a seed, controlled timing, repeated runs, or isolated stress to make the failure easier to trigger. Check that the added stress exposes the original symptom.
- For a performance regression, save a baseline before changing code. Compare revisions using the same workload, data, environment, and warmup. Check output correctness and errors alongside timings. Use comparable runs to see whether the difference exceeds normal variation.
- If a local check is blocked, trace the available evidence and state exactly what capture, fixture, or access would let you reproduce it. Keep any diagnosis provisional until a check or direct runtime evidence can distinguish it from the alternatives.

## Trace the cause

1. Read the full error, check recent changes, and compare with a working revision or similar working path. Where a failure crosses components, follow the same request or job through the relevant boundaries. Check the input, output, and effective configuration on each side. Find the first place the failing run diverges from the expected behavior. Use existing traces when they show the divergence. Otherwise add a narrowly scoped, tagged probe.
2. State the best explanation and what you expect to observe if it is true. When several explanations fit, rank them before testing and pick a probe that distinguishes the leading candidates. Change one variable per experiment. Use bisection when you have a repeatable check and known good and bad revisions.
3. Use the probe to show where the wrong state originates or which component first mishandles a valid state. If a probe makes the symptom disappear, check that it changed the suspected cause and that the original path still ran.

## Verify the fix

- When the request includes a fix, use the failing check or turn the minimized repro into a regression test at a seam that exercises the failure. Confirm it fails on the original code and passes with the smallest change that addresses the cause. If the test seam cannot reach the failure, use the original repro as evidence and record the coverage gap.
- Rerun the original scenario and the affected checks. Repeat flaky runs under comparable conditions and report failures out of runs before and after. For performance, report the baseline and new measurement with enough context to assess the comparison.
- If the fix fails, use the new evidence to revisit the investigation. If successive fixes move the symptom between components, re-examine the shared state or design assumptions before proposing a broader change.
- Remove temporary probes and report the cause, the evidence that established it, and the verification result. If verification is blocked, name the unverified claim and the check that would settle it. For diagnosis-only tasks, report the evidence and proposed change.

Sources: [Matt Pocock’s Diagnosing Bugs](https://github.com/mattpocock/skills/blob/3e16bfae7f8810fc16e49adce5e7fe0773c79762/skills/engineering/diagnosing-bugs/SKILL.md) and [Superpowers’ Systematic Debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md).
