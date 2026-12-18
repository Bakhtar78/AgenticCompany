# Establish a company

Use a private working copy. A fresh template has `initialized = false` under [company] in Config/Company.toml, an empty [employees] table and empty Agents and Projects directories. The samples are separate workspaces.

## Ask an assistant

> Read AGENTS.md. Start a company called Map Desk. We edit neighborhood walking guides. Appoint Rowan as Managing Editor and leave project selection to me.

The assistant should resolve any missing details, use the same initialization operation as the CLI when available and show the result. A read-only session can propose the files but cannot save them. The protocol is a set of instructions for a file-aware assistant.

## Run the command yourself

From a clean checkout run

```sh
python3 tools/company.py init "Map Desk" --mission "Edit neighborhood walking guides" --agent Rowan --role "Managing Editor"
python3 tools/company.py check --verify
```

Expect one employee. Open Company/Structure.md and Company/Profile.md. Edit the new role's duties and skill list to match the job. A repeat init refuses to overwrite a company. For a separate directory the earlier `python3 tools/company.py start ../MapDesk "Map Desk"` command is available on a pristine template. It uses a generic mission and excludes the examples.

## File-only setup

1. Confirm the empty state above. Keep the initialized flag false until the records agree. Generate two distinct UUIDs using a trusted local UUID generator.
2. In Company/Profile.md write the name and mission. Create Company/History.md with the founder's appointment. Add Company/Decisions.md, Company/Roadmap.md, Shared/MEMORY.md and Shared/Tasks.md with empty headings.
3. Copy Templates/Agent to Agents/EMP-0001. Fill in Profile.md and Instructions.md. In Config.toml replace EMP-REPLACE with EMP-0001 and enable Management/Project-Planning, Management/Report-Writing and Management/Task-Delegation in the skills list. Keep the initial memory free of example records.
4. Replace Company/Registry.toml with the entry below. Substitute the second UUID, name and role. Create Company/Structure.md showing the founder above the first employee.
5. In Config/Company.toml set id to the first UUID, name to the company name and default_agent to EMP-0001. Keep all other preferences. Check the registry, folder and manager, then set initialized to true last. Run `python3 tools/company.py check` when available to generate the managed chart.
6. If interrupted, inspect the existing files and finish the missing steps with the same IDs. Never clear a registry to bypass the setup guard.

```toml
[employees."EMP-0001"]
uuid = "REPLACE-WITH-EMPLOYEE-UUID"
name = "Rowan"
role = "Managing Editor"
path = "Agents/EMP-0001"
reports_to = "FOUNDER"
status = "active"
```

## First assignment

Copy Templates/Project/Basic to Projects/First. Replace TASK-ID, PROJECT-NAME and OWNER-ID throughout that copy with FIRST-01, First and EMP-0001. Define the outcome and test in README.md and Tasks.md, then mark the task Assigned.

> As EMP-0001, review FIRST-01, propose three onboarding questions with one reason each and save the findings for founder review.

In a fresh session ask for the task owner, evidence, decision state and next action. Expect a pending proposal until a decision is recorded. Expand using the [organization guide](Organization.md).
