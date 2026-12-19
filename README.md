# Agentic Company

Create a company of AI assistants in a repository you own. Start with one person, give them a repeatable skill and add a team when the work needs separate owners. Identities, responsibilities and decisions stay in files when models change.

**[Set up your company](Docs/Getting-Started.md)** · [Explore three companies](Examples/README.md) · [See the architecture](Docs/Architecture.md)

## Start with a conversation

Open a private copy in a file-aware assistant and say

> Read AGENTS.md. I want to start a company. Help me define the mission and the first employee.

The framework starts with no company folders. Setup creates the company, its first employee and a reporting chart. Each later session reads your own registry and project records.

## Choose your starting point

| Folder | What you will find |
| --- | --- |
| [Framework](Framework/README.md) | Standards, reusable templates, eleven skills and host guides |
| [Examples](Examples/README.md) | Three fictional companies with decisions and evidence |
| [Docs](Docs/Getting-Started.md) | How to start, hire, delegate, preserve knowledge and move a company |
| [Tools](Tools/README.md) | Optional Python setup and validation commands |

To create a separate workspace from a clean checkout, use Python 3.11 or newer.

```sh
python3 Tools/company.py start ../MapDesk "Map Desk" --mission "Edit neighborhood walking guides"
```

Open the new MapDesk folder to work there. The original framework stays unchanged. For setup inside a private template repository or without Python, follow [Getting Started](Docs/Getting-Started.md).

## Learn by following a decision

| Company | People | Exercise | Evidence |
| --- | ---: | --- | --- |
| [Fieldnote Press](Examples/Solo-Company/README.md) | 1 | Pick a newsletter topic | Raw clicks, delivery counts and a draft |
| [Batch & Bloom](Examples/Small-Startup/README.md) | 4 | Allocate 36 boxes to 39 requests | Allocation table, two messages and independent review |
| [Papertrail Studio](Examples/Software-Studio/README.md) | 9 | Decide when an offline note is safe to call saved | Website copy, retry contract and mobile test matrix |

All three are fictional training cases. Their names, assignments and outcomes have no authority over your company.

## After setup

Use the [organization guide](Docs/Organization.md) to add employees and [memory guide](Docs/Memory.md) to resume projects. Run `python3 Tools/company.py check` after registry changes to refresh the chart. The assistant or human performs the work. Scheduling, live model calls and access enforcement belong to the host.

[Security](SECURITY.md) · [Migration](Docs/Migration.md) · [Contributing](CONTRIBUTING.md)
