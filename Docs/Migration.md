# Move an existing company

Freeze writes, inventory authorized files and back up the source. Restore to a private destination preserving UUIDs and history. Reconnect secrets separately. Compare the inventory and restrict provider access before resuming.

Run the check and open a fresh session with a different model. Recover the owner, decision, report and next action for a known task. If the results disagree, stop writes and return to the original workspace. Use the starter only for a new organization.

## Upgrading an earlier workspace

Keep an existing company in its own private repository. Do not initialize over it or replace its registry. Work in a backup first.

1. Copy the new Framework, Docs and Tools into the backup. On case-insensitive systems rename the old tools directory through an intermediate name before installing Tools. Preserve any custom scripts.
2. Review and merge your own earlier Skills, Templates and Adapters into their matching Framework subdirectories. Keep skill references relative to Framework/Skills. Preserve all customized policies and employee records. Review the new AGENTS.md alongside your existing instructions.
3. For an established company keep its Config/Company.toml and IDs. Add initialized = true under [company] only when the registry, profiles and policies are consistent. An older valid registry without the flag remains readable.
4. Run `python3 Tools/company.py check`, inspect Company/Structure.md and compare a known task, owner UUID and report with the backup. Run `python3 Tools/company.py check --verify` before switching over.

For a previous unused template with empty operational folders, take a fresh copy instead of merging layouts. For a partial setup, inspect existing files and finish the missing records by hand using [the setup guide](Getting-Started.md#file-only-setup). Preserve existing IDs.
