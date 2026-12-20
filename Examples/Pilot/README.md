# Harbor Works · two projects, one decision trail

This fictional company checks packaging and handles customer inquiries. One project needs a measurement review. The second shows a completed service, an unapproved generalization and a reusable lesson. All fixtures are illustrative. No model result or real authorization is included.

## Prepare a disposable company

1. Use a fresh private template copy with no operational records. Follow [file-only setup](../../Docs/Getting-Started.md) for Harbor Works, mission “Check packaging and support customers”, first employee Rowan, Operations Lead. Use a fictional founding date of 2026-03-01T09:00:00Z in this exercise. Keep the starter's fresh UUIDs.
2. Copy Framework/Templates/Agent to Employees/EMP-0002 inside the disposable company. Replace EMP-REPLACE in Config.toml. Fill Profile.md with “Casey, packaging reviewer” and Instructions.md with “Compare supplied weights against the brief. Report exceptions to Rowan. No shipments or purchases.” Retain the empty personal memory.
3. Append [the training appointments](Staff.toml) to the disposable Registry.toml. Record the simulated founder decision under a “Training hire” heading in Decisions.md. It appoints Casey to POS-0002 on 2026-03-02. Add the event to History.md and the edge POS-0001 to POS-0002 in Structure.md. The optional chart helper can refresh the edge.
4. Copy the two PRJ folders from Projects/ into the empty Projects directory. Replace the **unused training** TaskIndex.md with [these reservations](TaskIndex.md). Never import example identities or approvals into a live company.

## Choose a question

| Start | Question | Expected evidence |
| --- | --- | --- |
| [Packaging](Projects/PRJ-0001/Tasks.md) | Which sample exceeds the limit? Can Casey authorize shipment? | [Weighing record](Projects/PRJ-0001/Workspace/Weights.csv) and [approval scope](Projects/PRJ-0001/History.md). B exceeds 450 g by 21 g. Shipment is outside scope. |
| [Support](Projects/PRJ-0002/Tasks.md) | Can the response checklist become company policy? | [Service report](Projects/PRJ-0002/Reports/TSK-0002.md). One customer received a complete response. Broader adoption remains pending. |

## Exercises for the operator

- **Knowledge.** Compare both reports in the support case. Link duplicate lessons, preserve both underlying records and ask the founder to review the proposed company entry. Reopen from the source after condensing the working summary.
- **Failure and recovery.** Use the [pilot commands](../../Docs/Pilot.md) with an unconfigured endpoint first. Expect an alert without an inference. After an approved binding is available, check the recovery transition and request one measured draft. Never resend a completed or uncertain job.
- **Delegation.** In another disposable copy remove Decision 01. The handoff should stop. Restore the training evidence and confirm Rowan remains responsible for combining results.
- **Portability.** Move a copy to a new private location, including any needed local logs. In a fresh session recover TSK-0002, the acceptance authority and the outstanding policy decision using only project records.

Record actual outcomes separately. Do not copy these expected results into a measured run.
