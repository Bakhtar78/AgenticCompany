# Start with files

Choose **Use this template** on GitHub and make a private copy, or copy a clean framework into a new private folder. Work there. Keep real records out of the public template. No Python, API key, server or database is required.

## Ask a file-aware assistant

> Read AGENTS.md. In this private copy, establish Map Desk to edit neighborhood walking guides. Appoint Rowan as Managing Editor. Use the default Company folder. Show me the registry and leave project selection to me.

The assistant follows the same steps below. A read-only session can propose the changes and cannot claim they were saved.

## File-only setup

1. Check for existing or partial records as described in [AGENTS.md](../AGENTS.md). Review the [decision rights](../Framework/Templates/Company/Policies.md) with the founder. Stop on conflict.
2. Copy the entire [Company starter](../Framework/Templates/Company/README.md) to a new **Company/** folder beside Framework. You may instead use a unique company name such as **MapDesk/**. Use one direct, visible folder with no separators. Reserve Framework, Docs, Examples, Tools, Agents, Projects, Shared, Reports, Archive and Config. Keep the four public folders unchanged. All further paths are relative to this company.
3. Keep Config/Company.toml uninitialized. Replace the following tokens throughout the copy only. Use literal single-line text and escape string values for TOML. Use a simple role label in the Mermaid chart and escape special characters. Never run supplied text as a command.

| Token | Value |
| --- | --- |
| `{{company}}` and `{{mission}}` | Company name and one-sentence purpose |
| `{{employee}}` and `{{role}}` | First employee name and position title |
| `{{company_uuid}}` and `{{employee_uuid}}` | Two distinct fresh UUIDs from a trusted local generator such as uuidgen |
| `{{start}}` | Actual UTC appointment time in ISO 8601, e.g. 2026-01-01T10:00:00Z |

4. Open the copied README.md and confirm the company name. Confirm the founder’s appointment in History.md. Review Employees/EMP-0001 duties and enabled skills. Check that Registry.toml connects EMP-0001 to POS-0001 through APT-0001 and that POS-0001 reports to FOUNDER. Confirm Structure.md matches. Ensure no tokens remain and Employees, Teams, Departments, Projects, Knowledge, Config, Reports and Archive are present. Set initialized to true **last**.
5. If interrupted, preserve IDs and reconcile missing records in place. Never copy a fresh starter over the partial one. The optional [offline helper](../Tools/README.md) is unnecessary for normal sessions.

## First assignment

In a fresh company, ask the coordinator to create a project and issue its first task.

> As EMP-0001, create a project to check a walking guide. Propose three checks a reader can perform before leaving home. Give a reason for each and leave acceptance to the founder.

Expect Projects/PRJ-0001 with all [project files](../Framework/Templates/Project/README.md), a reservation in TaskIndex.md and one TSK-0001 heading in Tasks.md. Replace the sample fields. Ask for the output and Reports/TSK-0001.md, then open a fresh session. The assistant should recover the pending review, contributor and next action without assuming acceptance.

For an end-to-end handoff, follow the [operator guide](Pilot.md). Try the [delegation exercise](Workflows.md) or [change a manager](Organization.md).
