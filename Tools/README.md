# Optional tools

[File-only setup](../Docs/Getting-Started.md#file-only-setup) remains the default. Use Python 3.11+ from the workspace root only when needed. Choose a single setup path per destination.

| Command | Effect |
| --- | --- |
| `python3 Tools/company.py init "Map Desk" --mission "Edit walking guides"` | Fill the same Company starter in a private copy |
| `python3 Tools/company.py start ../MapDesk "Map Desk" --mission "Edit walking guides"` | Create an independent workspace without examples |
| `python3 Tools/company.py check` | Check organization records and refresh the chart |
| `python3 Tools/company.py check --verify` | Inspect without writing and reject stale charts |
| `python3 Tools/company.py check --example Small-Startup --verify` | Inspect an earlier training case |
| `python3 Tools/pilot.py watch` | Probe the coordinator's approved local model listing once |
| `python3 Tools/pilot.py send --help` | Show task-scoped messaging options |
| `python3 Tools/pilot.py dm --help` | Send direct mail without a project or task |
| `python3 Tools/pilot.py inbox --as FOUNDER --unread` | List addressed unread mail across authorized logs |
| `python3 Tools/pilot.py ack --help` · `status --help` | Confirm delivery or reading and inspect receipts |
| `python3 Tools/test_mail.py` | Run offline messaging regressions |
| `python3 Tools/pilot.py inbox --help` | Show how to retrieve local messages |
| `python3 Tools/pilot.py run --help` | Show how to run an explicitly queued draft request |

Setup accepts --agent and --role. Never repeat setup to repair an existing company. The checker covers current seat holders, reporting chains and references. Review dates, historical overlaps, authority and task records manually. See [recovery](../Docs/Migration.md).

The optional pilot requires a trusted POSIX operator. Model calls require an explicit `run` or separately authorized [one-shot mail draft](../Docs/Mail-Notices.md). Read [the pilot guide](../Docs/Pilot.md) before use. Scheduling and access enforcement belong to the host.
