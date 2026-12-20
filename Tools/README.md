# Optional offline tools

Use Python 3.11+ from the repository root. No package install, credentials or provider calls are required.

| Command | Effect |
| --- | --- |
| `python3 Tools/company.py start ../MapDesk "Map Desk" --mission "Edit walking guides"` | Build a standalone company in a new sibling folder without examples |
| `python3 Tools/company.py init "Map Desk" --mission "Edit walking guides"` | Create operational records in this private copy |
| `python3 Tools/company.py check` | Validate a clean framework or validate an existing company and refresh its chart |
| `python3 Tools/company.py check --verify` | Check without writing changes |
| `python3 Tools/company.py check --example Small-Startup --verify` | Validate one training case against the shared skills |
| `python3 Tools/test_studio.py` | Run regression tests from a clean framework checkout |

Both setup commands support `--agent` and `--role`. Never rerun initialization to recover a company. Follow [migration and recovery](../Docs/Migration.md).
