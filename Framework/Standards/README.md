# Company standards

Start with the founder's mission, operating limits and first role. Make responsibilities explicit before adding another employee. A new company receives independent identifiers. Moving an existing company preserves its identifiers.

## Defaults and destination

| Starting material | Working copy created at setup |
| --- | --- |
| [Company.toml](Company.toml) | Config/Company.toml with a new UUID, name, default employee and active flag |
| [Models.toml](Models.toml) | Config/Models.toml with example provider bindings |
| [Policies](Policies.md) and [model policy](Model-Policy.md) | Company/Policies.md and Company/Model-Policy.md |
| [Knowledge](Knowledge/Index.md) | Shared/Knowledge for reviewed conventions |

The defaults remain reusable. Edit operational values in the working company after setup.

## Record ownership

- **Company** owns the profile, registry, reporting chart, decisions, roadmap and change history.
- **Agents** holds each employee’s profile, instructions, memory and configuration. Identify the employee through the registry before reading role files.
- **Projects** owns tasks, reports, handoffs and decisions. Keep one authoritative task per ID.
- **Shared** holds reviewed knowledge and cross-project references. Keep private details scoped to the assigned project.
- **Config** stores company settings and model aliases. Supply credentials through the host.
- **Reports** groups organization-wide management, technical and review summaries. Link to the underlying project evidence.
- **Archive** preserves retired records and attribution.

Use [Getting Started](../../Docs/Getting-Started.md) for initialization, [Organization](../../Docs/Organization.md) for staffing and [Migration](../../Docs/Migration.md) for continuity.
