# Operate a local pilot

Choose a disposable private copy for a first rehearsal. A person or a file-aware assistant can perform the entire record workflow. Only the optional monitor, local inbox and model invocation use Python. Nothing runs at startup.

## Correspondence

For file-only exchange see the [mailbox guide](../Framework/Templates/Company/Communications/README.md). For optional CLI use, first read the trusted operator limits below. In an existing company, copy just the missing mailbox guide, update ignore rules and keep existing records intact. Runtime storage is created on first direct send. No old events are re-sent. Back up private logs separately; rollback preserves them but older helpers cannot display direct mail.

```sh
echo 'Can we discuss timing?' | python3 Tools/pilot.py dm --as EMP-0001 --to FOUNDER --id MSG-time
python3 Tools/pilot.py inbox --as FOUNDER --unread
python3 Tools/pilot.py ack --as FOUNDER --id MSG-time --delivered
python3 Tools/pilot.py ack --as FOUNDER --id MSG-time --read
python3 Tools/pilot.py status --as EMP-0001 --id MSG-time
```

`queued` means saved. A recipient confirms delivery to their client with `--delivered` and actual reading with `--read`. Listing mail changes neither. An explicit read also confirms receipt. Direct IDs are company-wide; project IDs remain local to each project. For project receipts and status add the project ID after the command. Retry with identical ID and payload after inspecting prior effects.

The combined inbox scans direct and project logs as a trusted operator, filtering by recipient and current task access. Use it only with permission to process all those logs. Project-specific inboxes retain activity events. Unread views include messages only; older messages lacking receipts count as unread. Manual notes require separate checks. File access is the real confidentiality boundary. Never give untrusted employees shared access to the logs or use `--as` as proof of identity.

## Optional session notice

See [session notices](Mail-Notices.md) for the opt-in OpenCode adapter, one-shot local reply drafting and rollback. Mail works without either. A failed signal does not undo a saved message or prove a failed delivery.

## Hand off work using files

1. Follow [setup](Getting-Started.md). Open the copied company README, select an active employee and reserve the task. Use the [task rules](../Framework/Operations.md#projects-and-tasks) before changing an owner.
2. In project History.md append a dated message with a stable message ID, task, sender, intended recipient, permitted brief and next action. Use an authorized private channel for sensitive details. Record the manager notice on assignment and every state change.
3. The recipient checks their appointment, scope and current task before acting. Record receipt against the same message ID. Before retrying, look for prior effects, drafts and delivery evidence. Escalate uncertainty.
4. Save observations and limitations in the task report. Update Tasks.md, MEMORY.md and History.md together. Only the acceptance authority can close the work. Condense reviewed lessons using the [memory guide](Memory.md).

## Optional local execution

Use `Tools/pilot.py` from a trusted private workspace on macOS or Linux with Python 3.11+. The operator must already have permission to act for the selected employee. The `--as` argument selects a role. It provides no authentication or filesystem isolation. Keep separate OS permissions for restricted projects. Never expose this CLI as a shared service.

The following commands use the pilot exercise under `Examples/Pilot` in the public template IDs. For a live project substitute its approved IDs. Use one operator at a time. Review policies, any pauses and the actual transfer authorization before sending or running.

### 1. Send and receive

```sh
printf '%s\n' 'A weighs 422 g. B weighs 471 g. The limit is 450 g. Which exceeds it and by how much?' |
  python3 Tools/pilot.py send PRJ-0001 TSK-0001-001 --as EMP-0001 --to EMP-0002 --id MSG-001 --work
python3 Tools/pilot.py inbox PRJ-0001 --as EMP-0002
```

Omit `--work` for reports in any recorded task state, including Review and Completed. The project must still be active and both participants authorized. Only the current owner can receive a work request. Project participants must be the founder, project owner, task owner, reviewer or resolved manager. The helper requires the task fields and reservation format shown in [Workflows](Workflows.md). Execution of delegated children requires that example's explicit approval line and history anchor. Review actual authority separately.

### 2. Choose a model before inference

Use an already approved, locally installed Ollama model. In the company's Config/Models.toml, set models.local.model to the exact installed tag including its version. Keep providers.workstation.type set to local and base_url set to the approved http://127.0.0.1:11434 endpoint. In the employee's Config.toml set model.default to local. Configure the coordinator too if monitoring it. Keep aliases in policy.private_models. Verify local-only processing and enforce network restrictions at the host.

For an optional fallback configure another approved local model alias, add it to policy.private_models and explicitly enable fallback in that employee's configuration. The helper considers only reachable models listed locally. It never installs a model, starts a service or selects a cloud endpoint. Changing a binding leaves task and employee identities intact.

### 3. Monitor the coordinator

```sh
python3 Tools/pilot.py watch --count 3 --interval 10
```

The watchdog independently checks the coordinator's current appointment and model listing. It never asks a language model to evaluate availability. It emits state transitions to the terminal and, when the company is identifiable, Reports/Health.jsonl. Ready means the configured tag is listed, not that generation succeeded. Fallback means a preapproved alternate is available. Alert means intervention is needed. A degraded final state exits with code 2. Run again after restoring the service. Exit after the requested checks is intentional.

### 4. Run once and review

```sh
python3 Tools/pilot.py run PRJ-0001 --id MSG-001 --as EMP-0002
python3 Tools/pilot.py inbox PRJ-0001 --as EMP-0001
```

Only the task objective, limits and supplied brief go to the model. The output is untrusted draft text, with elapsed milliseconds and token counts when reported. There is no tool execution or automatic acceptance. Copy reviewed evidence into the normal task report and reconcile task state and manager notices by hand.

The optional ledger is Projects/<ID>/Reports/Activity.jsonl. It holds local messages, requests, attempt markers and drafts. The manager gets queue and attempt events. The reviewer and owner get the draft. These logs are excluded from Git by default. Keep approved records in the project and back up necessary local logs privately before moving.

| Outcome | Next action |
| --- | --- |
| Same ID and identical send | Read the existing message. A changed payload requires a new ID. |
| No available model before start | Restore an approved local endpoint, then retry the same ID. |
| Started without a draft, timeout or uncertain response | Inspect the ledger and effects. The same ID is blocked. Only issue a new request after reconciliation. |
| Draft present | Check the result against the task. Reusing the ID cannot run it again. |
| Handoff interrupted | Compare the last durable event, task history and report. Record any missing notice before resuming. |

For a measured run record model tag, elapsed time, token counts if available, expected answer, observed draft, reviewer and decision. A reachable endpoint alone is insufficient evidence of a model run.

## Operator review record

Keep actual observations in the disposable project's report. Leave unobserved values blank. Record the date, host, operator and exact revision alongside the table.

| Exercise | Expected evidence | Observed result and reference |
| --- | --- | --- |
| Setup and relocation | Named company README, same appointments and report after moving | |
| Scope and transfer | No execution without authority or after owner change | |
| Knowledge recovery | One reviewed summary with both sources retrievable | |
| Loss and recovery | Alert, fallback if approved and available, then a return to ready | |
| First draft | Correct task, model, time, usage when provided and draft for review | |
| Retry and handoff | No second generation for the same attempted ID, manager can resume | |
| Final acceptance | Reviewer's decision and any blockers recorded separately | |
