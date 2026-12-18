# Agentic Company

Build an AI organization from files you own. Start with one assistant, teach it a reusable skill and create a team when the work needs separate owners. Employees keep their identity, history and responsibilities when you switch models.

[Start a company](Docs/Getting-Started.md) · [Explore the studio](Company/Structure.md) · [Try a handoff](Docs/Workflows.md) · [Choose a host](Docs/Adapters.md)

## Two ways to begin

**Explore the full example.** The root is Papertrail Studio, a fictional company with nine roles, eleven skills and two nested teams. Start with the [website](Projects/Website/README.md) and follow its design question into the [application](Projects/Application/README.md). Every sample decision and report is a rehearsal.

**Build your own.** From a clean copy run the following with Python 3.11 or later. This creates a separate folder with one coordinator, new identifiers, blank project records and a shared skill library. Choose any industry and reporting structure.

```sh
python3 tools/company.py start ../MyCompany "My Company"
cd ../MyCompany
python3 tools/company.py check
```

The generated folder has no Git remote. Keep real company records in a private workspace.

## Who reports to whom?

<!-- company-chart:start -->
```mermaid
flowchart TD
  FOUNDER["Founder"]
  FOUNDER --> EMP-0001["EMP-0001 · Orion · Chief of Staff"]
  EMP-0001 --> EMP-0002["EMP-0002 · Atlas · CTO"]
  EMP-0001 --> EMP-0003["EMP-0003 · Forge · Software Engineer"]
  EMP-0001 --> EMP-0004["EMP-0004 · Muse · Creative Director"]
  EMP-0003 --> EMP-0005["EMP-0005 · Nexus · Backend Developer"]
  EMP-0003 --> EMP-0006["EMP-0006 · Pixel · Frontend Developer"]
  EMP-0003 --> EMP-0007["EMP-0007 · Nova · Mobile Developer"]
  EMP-0007 --> EMP-0008["EMP-0008 · Swift · iOS Developer"]
  EMP-0007 --> EMP-0009["EMP-0009 · Droid · Android Developer"]
```
<!-- company-chart:end -->

## Where work lives

| Question | Open |
| --- | --- |
| Who can make this decision? | [Policies](Company/Policies.md) and [registry](Company/Registry.toml) |
| How do I add an employee or team? | [Organization](Docs/Organization.md), [agent files](Docs/Agents.md), [teams](Docs/Teams.md) |
| How does a new chat resume work? | [Session instructions](AGENTS.md) and [memory](Docs/Memory.md) |
| Can I use another model or host? | [Routing](Docs/Model-Routing.md) and [migration](Docs/Migration.md) |
| How do I protect project data? | [Security](Docs/Security.md) and [configuration](Docs/Configuration.md) |

## What runs today

A file-aware assistant or human performs the work. Markdown and TOML capture decisions, permissions and model preferences. Python is optional for validation and setup. No background service, automatic delegation, provider calls or synchronization is included.

After editing the registry, run `python3 tools/company.py check` to validate it and refresh the reporting chart. Use `python3 tools/company.py check --verify` for a read-only check. Run `python3 tools/test_studio.py` in the original example. The test script uses disposable fixtures. See the [architecture](Docs/Architecture.md), [FAQ](Docs/FAQ.md) and [contribution guide](CONTRIBUTING.md).
