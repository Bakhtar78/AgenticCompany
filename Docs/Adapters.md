# Working with a host

Choose [Codex](#codex), [OpenCode](#opencode), [Claude Code](#claude-code), [Cursor](#cursor) or the [generic template](#generic-template). All are optional. No host configuration, plugin, Python or background process is required.

Open only the authorized private workspace. Check the actual model destination, file boundaries and tool permissions before sharing records. Use [configuration order](Configuration.md) to resolve model aliases. Give the host the root [session protocol](../AGENTS.md) explicitly and apply [session roles and tool access](../Framework/Operations.md#session-roles-and-tool-access). A prompt alone cannot enforce isolation.

The examples use the fictional [approved weight check](Workflows.md#what-the-records-look-like) with a measurement sheet supplied by its custodian. Substitute your issued task and authorized evidence. If the records or measurements are missing, report the gap. Never fabricate readings.

## Codex

Start in the private workspace root. Check which instructions apply to the working directory and what the sandbox allows. Ask for supporting work explicitly only when authorized and available.

> Read AGENTS.md. As EMP-0003 on TSK-0036-001, inspect the approved sheet and draft a comparison for Morgan. List missing evidence. Leave files unchanged.

Nested instructions can affect the session. A writable sandbox cannot authorize acceptance. If a necessary file is outside the permitted roots, ask its custodian for a scoped extract.

[Instruction discovery](https://developers.openai.com/codex/guides/agents-md/) · [Subagents](https://developers.openai.com/codex/subagents/)

## OpenCode

Use the primary agent to coordinate. Inspect the active rules for reads, edits, shell and subagent invocation, including the helper's own limits. Check the installed version before interpreting rule names.

> Read AGENTS.md as EMP-0003. For TSK-0036-001, if permitted, give a read-only subagent only the two approved rows and the 450 g limit. Return row references and differences in grams to me. No commands, edits, network or further delegation.

An allowed invocation does not guarantee safe access in the child. If the helper cannot be confined, perform the comparison directly within scope. A host confirmation to use a tool cannot transfer the task to another employee.

[Agents](https://opencode.ai/docs/agents/) · [Permissions](https://opencode.ai/docs/permissions/)

## Claude Code

Supply AGENTS.md explicitly. Check applicable CLAUDE.md instructions and the active permission mode. Give any authorized helper the relevant constraints and evidence directly.

> Follow AGENTS.md. As EMP-0003, return a draft for TSK-0036-001 with each weight, its source row and whether it exceeds 450 g. Stop before saving or sending.

A subagent may have different context and tools. Do not rely on it seeing the parent conversation or earlier prompts. If a write asks for confirmation, keep the draft unsaved under this request.

[Memory](https://code.claude.com/docs/en/memory) · [Subagents](https://code.claude.com/docs/en/sub-agents)

## Cursor

Open the private folder. Check applicable project rules and the selected mode. Reference AGENTS.md and the permitted task evidence explicitly. Use a mode with edits disabled for inspection when available.

> Follow AGENTS.md. For EMP-0003 on TSK-0036-001, compare the two approved rows. Show proposed report text and unresolved questions in chat only.

Selected context may omit the transfer decision. Verify the source before proceeding. A context selection is no access boundary. If the workspace exposes unrelated private data, use an approved extract in an isolated session.

[Rules](https://cursor.com/docs/context/rules) · [Modes](https://cursor.com/docs/agent/modes)

## Generic template

For a local model, custom runner or chat without file access, an authorized operator can verify the records and supply permitted excerpts. Verify local-only processing where required. See the optional [local pilot](Pilot.md).

> Follow the supplied AGENTS.md and operating rules. Act as [employee] in [primary/supporting] capacity for [task, owner, decision reference]. Use only [inputs] for [objective and test]. Allowed tools and targets are [scope]. Ask before [actions]. Exclude [actions and destinations]. Stop at [budget or expiry]. Return [evidence, effects, blockers and next action] to [recipient]. Do not delegate further.

For example, provide two approved rows for a comparison against 450 g and request a draft only. Without verified write access the operator must review and save it. A disconnected chat cannot confirm persistence or current permissions.

## Compatibility drill

Repeat the [recovery exercise](Workflows.md#recover-after-a-host-change) in a fresh session. Recover contributor, evidence, restrictions, approval state and next action without opening unrelated records.
