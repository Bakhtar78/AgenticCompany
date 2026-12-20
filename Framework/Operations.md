# Operating rules

Apply [the principles](../PRINCIPLES.md), host limits and the selected company's Policies.md and Model-Policy.md. Stop on conflict. All paths below start in that company unless prefixed with Framework. Use English records. Read the relevant section of this file before changing any records. Read only records needed for the action.

## Authority

- The founder can address any active employee. Confirm the request's scope and record its source. A direct task needs no extra managerial approval. Follow the delegation rule for any later transfer.
- Require explicit founder authorization for hiring, structural changes, publication, spending or security changes. Record the decision, date, source and scope in Decisions.md. Distinguish proposed, approved, rejected and superseded decisions. Never treat a review as approval.
- A title, skill or model alias grants no tool access. Observe project restrictions on every attempt. Stop if authority, confidentiality or identity cannot be resolved.

## Organization

Registry.toml owns identities and relationships. Allocate the next unused number per prefix with at least four digits. Never recycle IDs. Preserve closed entries. A folder always uses the entity's ID.

| Record | Meaning |
| --- | --- |
| EMP | One employee UUID, name and status. Keep Profile.md, Instructions.md, Config.toml and MEMORY.md in Employees/EMP-… |
| POS | One seat with a title and reports_to pointing to another POS or FOUNDER. Each chain must reach FOUNDER without a cycle. |
| APT | A dated appointment of one EMP to one POS, with an authority reference. An empty end denotes the current holder. |
| DEP / TEAM | Independent department or team with a name and lead position. A team may reference one department. Keep unit knowledge under Departments/DEP-… or Teams/TEAM-… |
| MEM | A dated link from an employee to a team or department, with authority. Multiple distinct memberships are allowed. Membership grants no reporting authority. |

Use UTC timestamps and half-open intervals. Start a replacement at or after the previous end. Reject overlapping appointments for a seat or employee, dangling references and duplicate open memberships. Only an active employee with one current appointment can accept work. A vacant position stays in the chart. Route escalations to the nearest occupied superior or founder. Never allow self-approval.

**Hiring.** First consider a skill. If recurring work needs independent ownership, document alternatives, seat, supervisor, scope, access, cost and success test. After approval, copy Framework/Templates/Agent to Employees/<ID>, fill all four files, issue a fresh UUID and record the appointment. For a unit copy Framework/Templates/Unit into its ID folder. See the [worked example](../Docs/Organization.md).

**Transfer or departure.** Check open work, appoint a successor or record a vacancy. Close affected appointments and memberships with an end time. Append new records for new responsibilities. Never move a person's folder or overwrite their earlier attribution. Reassign work and the default coordinator before suspension, retirement or archival. Revoke actual access separately. Reactivation needs authorization.

**After every change.** Check references, dates, active owners and management chains. Append actor, old and new IDs, date and authorization to History.md. Refresh Structure.md from positions and open appointments. Keep notes outside chart markers. If interrupted, reconcile against history before resuming.

## Projects and tasks

1. Copy all of Framework/Templates/Project to Projects/PRJ-<number>. Set the ID, active owner, status, privacy, objective, acceptance authority and test. Preserve all standard folders. The owner defines specialist work under Workspace/ and describes it in README.md.
2. The designated coordinator is the sole issuer. On a request, read TaskIndex.md, reserve the next company-wide TSK number automatically in the same session and link its project heading. Begin at TSK-0001. Never ask the requester to invent an ID. For a child append the next unused three-digit suffix under that parent, e.g. TSK-0036-001. Expand digit widths as needed. Keep parent and children in one project. Preserve all reservations, even interrupted or cancelled ones.
3. Before execution verify one reservation, one matching Tasks.md heading, valid parent, outcome, acceptance test, active owner, reviewer and authority. If a number conflicts, a writer is concurrent or a record is incomplete, stop and reconcile first. Use one issuing session at a time. Files alone provide no locking. Use a pending request when the issuer is unavailable.
4. The owner may split work and retain children without another approval. Give each child its own test. If the owner reports to FOUNDER, the founder is the approving manager. To delegate for expertise or capacity, propose a recipient, scope, reason and dependencies. Keep the current owner until their direct manager approves the specific transfer. Apply the vacancy rule above. Resolve the manager from the transferring owner’s appointment. Record who approved, when and the evidence before the recipient starts. A rejection leaves the owner unchanged. The parent owner integrates results and remains accountable.
5. Move Created → Assigned → In Progress → Review → Completed. Record blockers and resume state, return failed reviews to In Progress and give cancellations a reason. Close a parent only after all children are accepted or explicitly cancelled, the combined test passes and the designated authority accepts the result.
6. On direct founder assignment and every status change, append a notice for the resolved manager to project History.md. Include task, actor, state, evidence and next owner. Managers check notices on resumption. The project history remains authoritative even when a host also sends a notice.

## Evidence and handoff

Write Projects/<ID>/Reports/<task>.md with task, contributor, date, objective, expected and observed results, limitations, time and costs if known, actual model attempts, review, decision evidence, risks and next owner. Cite the deliverable version or custodian. Separate observations, recommendations and approval. For independent review identify the reviewer and contributor separately.

Update Tasks.md and MEMORY.md together, append History.md and record accepted versions in Deliverables/README.md. Never discard prior evidence when summarizing. A fresh session must recover the owner, state, evidence, authority and next action without chat history. Company-level Reports/ may reference project reports without duplicating them.

## Knowledge review

Assign the [stewardship skill](Skills/Management/Knowledge-Stewardship/SKILL.md) within an issued task. Keep source evidence at its original scope. The receiving owner must review promotion to a wider audience. Preserve conflicting evidence and record any replacement before updating working memory. See [the five scopes](../Docs/Memory.md).

## Messages and recovery

Scope every message to an issued task and permitted participants. Keep a stable message ID, sender, recipient and next action. A request to prepare a draft never changes ownership or grants permissions. Notify the current manager of assignments, status changes and interrupted work. Follow the [pilot guide](../Docs/Pilot.md) for manual or local delivery.

Before retrying, inspect the task, previous attempt and any external effects. Switch only to an approved destination within the current data boundary. If the outcome is uncertain, preserve evidence and ask the responsible owner to reconcile it. Treat all generated text as a draft until reviewed.
