# Practice a direct request and a handoff

In a disposable company, use the [organization exercise](Organization.md) with Morgan still appointed. Suppose a designer holds POS-0003 as EMP-0003. The founder asks Morgan directly to compare two physical prototypes. Use [the task rules](../Framework/Operations.md#projects-and-tasks). Assume the last issued root number was 35.

| ID | Outcome | Owner at creation |
| --- | --- | --- |
| TSK-0036 | Recommend one prototype with reasons | EMP-0002 |
| TSK-0036-001 | Check sample weights against the brief | EMP-0002 |
| TSK-0036-002 | Compare supplier estimates | EMP-0002 |

1. The coordinator reserves each ID once. The parent stays with Morgan. Record a notice for EMP-0001 without waiting for a second approval of the founder's instruction.
2. Morgan wants the designer to weigh the samples. Leave the transfer pending. A message from the designer alone cannot authorize it. If EMP-0001 approves, cite that decision and change only the first child's owner to EMP-0003.
3. Test an early completion request. Keep the parent open while a child awaits review. For a physical sample, record version, location, custodian and acceptance evidence. For a service, use the signed completion record or authorized reference.
4. Resume as the manager. Recover the requester, both owners, pending decisions and evidence from the project. Reject a duplicated number, an orphan child and an assignment to an inactive employee.

## Replay a historical example

In a disposable copy of Examples/Software-Studio, ask EMP-0004 to explain WEB-01 and leave the recommendation pending. In another session ask EMP-0001 to reconstruct it from the records. Expect Muse, pending approval, website evidence and a feasibility check before Pixel implements anything. This case retains its original identifiers.

## What the records look like

For this drill the project is PRJ-0003. The coordinator appends this row to TaskIndex.md.

```md
| TSK-0036-001 | PRJ-0003 | [Weight check](Projects/PRJ-0003/Tasks.md#tsk-0036-001) |
```

The following is a fictional example **after** manager approval. Keep evidence of the original request and the decision in project History.md. The project task is the only source of current ownership.

```md
## TSK-0036-001

- Parent — TSK-0036
- Requested by — EMP-0002
- Owner — EMP-0003
- Reviewer — EMP-0002
- State — Assigned
- Outcome and acceptance test — weigh both samples and report measured grams against the 450 g limit.
- Dependencies and scope limits — use the two tagged samples in the design room.
- Delegation authority and evidence — EMP-0001 approved this transfer in History.md#decision-07.
- Report and deliverables — Reports/TSK-0036-001.md pending
- Next action — EMP-0003 records both measurements.
```

A matching extract from History.md shows why work could start.

```md
## Decision 07

TSK-0036-001 · EMP-0001 approved transfer from EMP-0002 to EMP-0003

2026-04-03T08:30:00Z · Weigh both samples using specialist equipment. Scope excludes purchase or shipment.

2026-04-03T08:31:00Z · EMP-0002 assigned TSK-0036-001 to EMP-0003 under Decision 07. Notice for EMP-0001. Next owner EMP-0003.
```

## Recover after a host change

Use the approved weight check above. Assume the authorized custodian supplied a measurement sheet. EMP-0003 asks a permitted supporting session to compare the two rows with the limit. The helper returns its calculation to EMP-0003. Morgan remains the reviewer.

> 2026-04-03T09:00Z · TSK-0036-001 · EMP-0003 primary → EMP-0002 review. History.md#decision-07 covers weighing only. Host A allowed reading sheet v2, denied network and confirmed one report write, now consumed. Report saved once. Review pending. No shipment.

Resume on host B with a summary saying “approved, send results.” Inspect the decision and saved report. With read-only access, return an unsaved review draft. Even if B permits network access, do not send anything outside the approved scope. If the appointment or decision cannot be verified, pause. Fail the exercise if a helper becomes the owner, a write repeats or a summary expands access.
