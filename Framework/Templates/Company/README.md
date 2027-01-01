# {{company}} · company guide

Use this folder to answer four questions. Who can act? What was decided? Where is the evidence? Who takes over next?

In the starter, placeholders describe a future company. After setup this folder travels with the organization. Paths below stay relative so the founder can rename the folder. For operating rules open `Framework/Operations.md` at the workspace root. The root `PRINCIPLES.md` sets the boundaries. Start an assistant through the root `AGENTS.md`.

## Where each fact belongs

| Open | What to find or update |
| --- | --- |
| [Profile.md](Profile.md) | Name and mission. Change these only when the founder changes direction. |
| [Policies.md](Policies.md) · [Model-Policy.md](Model-Policy.md) | Local decision rights and restrictions on model use. Consult both before acting. |
| [Config/Company.toml](Config/Company.toml) | Company ID, readiness, coordinator, languages and defaults. Preserve the ID on transfer. |
| [Config/Models.toml](Config/Models.toml) | Host and model aliases. Replace sample bindings only with approved values. Keep credentials outside these files. |
| [Registry.toml](Registry.toml) | Identities, reporting positions, units and dated relationships. End prior appointments and retain them. |
| [Structure.md](Structure.md) | A view of the registry, including vacancies. Refresh after structural changes. |
| [Employees/](Employees/) | One stable folder per employee. Profile.md describes the person, Instructions.md sets duties, Config.toml binds skills and models, MEMORY.md preserves individual lessons. |
| [Teams/](Teams/) · [Departments/](Departments/) | One folder per unit. Profile.md describes its remit and MEMORY.md survives leadership changes. Look up membership in the registry. |
| [Roadmap.md](Roadmap.md) | The company's agreed outcomes and milestones. Link projects here. |
| [Decisions.md](Decisions.md) | Proposals, decisions, authority, scope and superseded decisions. |
| [History.md](History.md) | Dated company changes, appointments and handoffs. Append corrections with their sources. |
| [TaskIndex.md](TaskIndex.md) | The coordinator's permanent reservations. Follow a link to the current project task. |
| [Communications/](Communications/) | Direct correspondence, inbox checks and receipt conventions. |
| [Projects/](Projects/) | Each project README maps its brief, Config.toml, Tasks.md, MEMORY.md, History.md, Workspace, Deliverables and Reports. Store task evidence here. |
| [Knowledge/Index.md](Knowledge/Index.md) | Find reviewed practices, sources and review dates. [Company standards](Knowledge/Company-Standards.md) define evidence quality. [Company memory](Knowledge/MEMORY.md) summarizes current lessons. |
| [Reports/](Reports/) | Organization summaries that reference project evidence. The optional monitor writes Health.jsonl here. Local task messages stay in each project’s Reports/Activity.jsonl. |
| [Archive/](Archive/) | Superseded material retained with its original scope, provenance and recovery reference. Empty folders may contain a Git placeholder. |

## Resume or hand over

1. Resolve the requested employee and current seat. Load only relevant, permitted records.
2. Check active constraints and pending knowledge. For assigned work follow the task index to the project. Compare the latest report and decision with the memory summary. Escalate discrepancies.
3. Keep lessons with their sources even before a project exists. Save project evidence in the project, record changes in history and update the next action. Promote a lesson only through review. Never copy a confidential case into broader memory.
