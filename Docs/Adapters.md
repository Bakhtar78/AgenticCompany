# Working with a host

Give the host the root AGENTS.md and the private workspace. Check the actual read, write and model permissions before loading scoped records. Use the company's Config/Models.toml to resolve aliases. A read-only session can return a proposed patch. See the [local pilot](Pilot.md) for an explicit, task-scoped model request.

| Host | How to start |
| --- | --- |
| Codex | Open the private workspace and review the allowed write locations. |
| Claude Code | Supply AGENTS.md explicitly as the operating protocol. |
| Local model | Connect an authorized file bridge and verify inference stays on the approved machine. |
| Custom runner | Provide a TOML reader, scoped file access, a model client and a review step for writes. |

**Compatibility drill.** Open a fictional pending recommendation in a new session as its manager. Recover contributor, evidence, approval state and next action. Fail the drill if the assistant invents approval or accesses an unrelated record.
