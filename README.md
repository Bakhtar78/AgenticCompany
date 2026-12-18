# Agentic Company

Create a company of AI assistants in a repository you own. Start with one person, give them a repeatable skill and add a team when the work needs separate owners. Identities, responsibilities and decisions stay in files when models change.

**[Set up your company](Docs/Getting-Started.md)** · [Explore three companies](Examples/README.md) · [See the architecture](Docs/Architecture.md)

## Start in your own repository

Use **Use this template → Create a new repository**. Choose private visibility for real records. Open your copy in a file-aware assistant and say

> Read AGENTS.md. I want to start a company. Help me define the mission and the first employee.

Or initialize the same working directory with Python 3.11+ and the standard library.

```sh
python3 tools/company.py init "Map Desk" --mission "Edit neighborhood walking guides" --agent Rowan --role "Managing Editor"
python3 tools/company.py check --verify
```

The first run assigns fresh identities, writes the founder-approved mission and creates one active role. A later session resumes the registered company. The template ships with no active employees or projects. Examples live outside your operational records.

## Learn by following a decision

| Company | People | Exercise | Evidence |
| --- | ---: | --- | --- |
| [Fieldnote Press](Examples/Solo-Company/README.md) | 1 | Pick a newsletter topic | Raw clicks, delivery counts and a draft |
| [Batch & Bloom](Examples/Small-Startup/README.md) | 4 | Allocate 36 boxes to 39 requests | Allocation table, two messages and independent review |
| [Papertrail Studio](Examples/Software-Studio/README.md) | 9 | Decide when an offline note is safe to call saved | Website copy, retry contract and mobile test matrix |

All three are fictional training cases. Their names, assignments and outcomes have no authority over your company.

## Operate and grow

- **Company, Config and Agents** hold [authority](Company/Policies.md), [identity](Docs/Agents.md), [model choices](Docs/Configuration.md) and reporting lines.
- **Shared and Projects** retain [knowledge](Docs/Memory.md), [tasks and handoffs](Docs/Workflows.md).
- **Templates and Skills** supply procedures for [new roles](Docs/Organization.md), [teams](Docs/Teams.md) and [skills](Docs/Skills.md).
- **Adapters and tools** describe [host integration](Docs/Adapters.md) and provide optional offline checks.

Run `python3 tools/company.py check` after registry changes to refresh the chart. The assistant or human performs the work. Scheduling, live model calls and enforcement of access rules belong to the host. See [security](SECURITY.md), [migration](Docs/Migration.md) and [contributing](CONTRIBUTING.md).
