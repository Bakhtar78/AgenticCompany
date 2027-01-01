# Optional session notices

The CLI writes a one-byte `<recipient>.signal` in `Communications/Mailboxes/` after saving a message or read receipt. A local file watcher reacts immediately. Startup and a one-minute reconciliation check recover missed events. The inbox remains authoritative. File-only handoffs still require the [regular checks](Pilot.md#correspondence).

The adapter uses OpenCode V2's [session instruction entries](https://opencode.ai/docs/build/plugins/server/). It places only an unread count and a fixed reminder in the addressed session. A busy agent sees the update at its next step boundary. An idle agent sees it when processing resumes. This does not open a turn or present a desktop banner. The reminder itself may consume context on the next turn. No receipt is inferred. Read the inbox and acknowledge explicitly. Access to the session, its forks or backups can reveal that mail exists; entries can persist through restarts and forks.

## Operator setup

Use only a dedicated trusted private workspace. Review all scripts and configuration first. The plugin runs Python as the operator outside interactive agent confirmation. It requires permission to scan **all** underlying mail logs. Enforce isolation at the host. Do not enable this on an untrusted checkout, shared service, remote filesystem or workspace with incompatible confidentiality boundaries.

1. Verify the installed OpenCode version supports `ctx.session.instructions.entry`, `ctx.session.get` and local server plugins. Confirm the recipient controls the target session in this workspace. Never infer identity from a title. Use a single private operator-controlled config and one session per employee. Do not fork or reassign a bound session.
2. Verify the absolute workspace and Python 3.11+ paths. Use the company ID in Config/Company.toml, employee UUID and current appointment in Registry.toml. Choose an explicit short UTC expiry. In a private copy only, add the following object to the existing `plugins` list per [OpenCode setup](https://opencode.ai/docs/build/plugins/). Replace every example value. Keep identifiers and configuration out of Git.

```json
{
  "package": "./Tools/opencode-mail.ts",
  "options": {
    "bindings": [{
      "root": "/absolute/private/workspace",
      "python": "/absolute/path/to/python3",
      "company": "company-uuid",
      "actor": "EMP-0002",
      "employee": "employee-uuid",
      "appointment": "APT-0002",
      "sessionID": "ses_replace",
      "until": "2026-03-01T10:00:00Z"
    }]
  }
}
```

3. Use disposable records first. Verify idle and busy delivery with two bound sessions, send while the recipient is offline, reconnect and check read acknowledgement. Measure time to the entry update separately from time to the next model step. Check that the other session sees nothing. A listener warning, unsupported API or stale binding requires manual inbox checks. The host must enforce session ownership. A binding is an operator assertion; the bridge rechecks company, employee, appointment and expiry on each scan.
4. Remove the binding before reassignment or revocation. Verify removal of the `company.mail` entry, including any inherited copies after an abrupt shutdown. Disable the plugin to roll back. Preserve logs, check pending mail manually, and reconcile any already-started draft. Removing a binding does not cancel an in-flight call.

## Optional one-shot local reply

Disabled by default. Only with explicit operator authorization for the recipient, sender, model, input scope and time window, add a `wake` field to the binding:

```json
{"enabled":true,"sender":"FOUNDER","since":"2026-03-01T09:55:00Z"}
```

Use the actual activation time for `since`, never backdate it. Follow the [local model checks](Pilot.md#2-choose-a-model-before-inference) first. Enforce loopback-only processing at the host and verify all fallback aliases. This enables **one** local draft attempt for the first eligible unread direct message from that sender since activation, including on reconnect. A durable start marker consumes the window even if the request fails. An earlier attempt on the same message blocks replay. No project messages, work requests, chat history or tools go to the model. The isolated model receives the DM and a fixed drafting instruction with a 128-token output limit. It does not resume a full interactive agent.

Inspect `reply_draft` in the recipient's combined inbox without `--unread`. Review as untrusted text. No automatic reply, acknowledgement, delegation or execution follows. Inspect `wake_started` and `wake_failed` in the private direct log after uncertainty. Obtain fresh authorization before another window.

## Offline checks

Run `python3 Tools/test_notice.py` with Node.js 22+ for a real local filesystem watcher, two simulated session endpoints, offline recovery, binding checks and a mocked model. The test does not install plugins or verify a live host. Record actual host version, observed delays, recovery and failures separately before claiming live support.
