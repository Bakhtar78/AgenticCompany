# Establish a company

A new checkout contains Framework, Docs, Examples and Tools. It has no company, active employees or project records. Choose a private destination before adding real data.

## Choose a destination

- **Independent company** — Keep the public framework untouched. Run the following from the framework directory. Use an existing parent directory and a new destination name.

```sh
python3 Tools/company.py start ../MapDesk "Map Desk" --mission "Edit neighborhood walking guides" --agent Rowan --role "Managing Editor"
cd ../MapDesk
python3 Tools/company.py check --verify
```

Open the new folder as a separate workspace. It includes local standards, skills, docs, templates and the checker. It has no Git history, remote, example companies or dependency on the original checkout. Use a private repository if you choose to track the new records.

- **In place** — Choose **Use this template** on GitHub, create a private repository and clone it. Run the init command below inside that copy. The examples remain available as training material. Pick one setup method per destination.

## Ask an assistant

> Read AGENTS.md. In this private copy, start a company called Map Desk. We edit neighborhood walking guides. Appoint Rowan as Managing Editor and leave project selection to me.

The assistant should resolve any missing details, use the same initialization operation as the CLI when available and show the result. A read-only session can propose the files but cannot save them. The protocol is a set of instructions for a file-aware assistant.

## Initialize a private copy in place

From a clean checkout run

```sh
python3 Tools/company.py init "Map Desk" --mission "Edit neighborhood walking guides" --agent Rowan --role "Managing Editor"
python3 Tools/company.py check --verify
```

Expect one employee. Open Company/Structure.md and Company/Profile.md. Edit the new role's duties and skill list to match the job. A repeat init refuses to overwrite a company.

## File-only setup

1. In a clean private copy, create Company, Config, Agents, Projects, Shared, Reports and Archive. Under Reports create Management, Technical and Reviews. Copy both TOML files from Framework/Standards into Config, both policy files into Company and the Knowledge folder into Shared. Keep initialized false until the records agree. Generate two distinct UUIDs using a trusted local UUID generator.
2. In Company/Profile.md write the name and mission. Create Company/History.md with the founder's appointment. Add Company/Decisions.md, Company/Roadmap.md, Shared/MEMORY.md and Shared/Tasks.md with empty headings.
3. Copy Framework/Templates/Agent to Agents/EMP-0001. Fill in Profile.md and Instructions.md. In Config.toml replace EMP-REPLACE with EMP-0001 and enable Management/Project-Planning, Management/Report-Writing and Management/Task-Delegation in the skills list. Keep the initial memory free of example records.
4. Create Company/Registry.toml with the entry below. Substitute the second UUID, name and role. Create Company/Structure.md with the heading “Reporting lines”. If working entirely by hand, show the founder above the first employee. Remove any manual diagram once the checker generates one.
5. In Config/Company.toml set id to the first UUID, name to the company name and default_agent to EMP-0001. Keep all other preferences. Check the registry, folder and manager, then set initialized to true last. Run `python3 Tools/company.py check` when available to generate the managed chart.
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

Copy Framework/Templates/Project/Basic to Projects/First. Replace TASK-ID, PROJECT-NAME and OWNER-ID throughout that copy with FIRST-01, First and EMP-0001. Define the outcome and test in README.md and Tasks.md, then mark the task Assigned.

> As EMP-0001, review FIRST-01, propose three onboarding questions with one reason each and save the findings for founder review.

In a fresh session ask for the task owner, evidence, decision state and next action. Expect a pending proposal until a decision is recorded. Expand using the [organization guide](Organization.md).
