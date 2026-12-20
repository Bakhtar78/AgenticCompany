# Optional offline helper

[File-only setup](../Docs/Getting-Started.md#file-only-setup) is the default. These alternatives use Python 3.11+ from a framework root. Choose one setup method per destination.

| Command | Effect |
| --- | --- |
| `python3 Tools/company.py init "Map Desk" --mission "Edit walking guides"` | Fill the same Company starter in a private copy |
| `python3 Tools/company.py start ../MapDesk "Map Desk" --mission "Edit walking guides"` | Build an independent workspace without examples |
| `python3 Tools/company.py check` | Check organization records and refresh the chart |
| `python3 Tools/company.py check --verify` | Inspect without writing and reject stale charts |
| `python3 Tools/company.py check --example Small-Startup --verify` | Inspect one earlier training case |

Setup accepts --agent and --role. Never repeat setup to repair an existing company. The checker covers current seat holders, reporting chains and references. Review dates, historical overlaps, authority and task records manually. The helper does not run models or deliver messages. See [recovery](../Docs/Migration.md).
