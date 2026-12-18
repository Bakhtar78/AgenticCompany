# Move an existing company

Freeze writes, inventory authorized files and back up the source. Restore to a private destination preserving UUIDs and history. Reconnect secrets separately. Compare the inventory and restrict provider access before resuming.

Run the check and open a fresh session with a different model. Recover the owner, decision, report and next action for a known task. If the results disagree, stop writes and return to the original workspace. Use the starter only for a new organization.

## Upgrading an earlier workspace

Keep existing operational folders at the root. Do not replace Company, Config, Agents, Shared or Projects with blank template files. Back up the workspace, review changes to tools and session instructions, then add `initialized = true` under [company] in the existing Config/Company.toml. Preserve the company ID and all employee IDs. Run the registry check and review the chart. Older missing flags are accepted as existing companies by the checker. Never run init to upgrade.
