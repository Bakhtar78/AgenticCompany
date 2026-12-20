# Preserve an existing company

For a pilot workspace, freeze writes and copy the whole private workspace. Preserve identifiers, history, approvals, custody references and permissions. Reconnect secrets separately. The company folder may be renamed as a single unit. Leave exactly one direct child with Registry.toml and Config/Company.toml. Check the chart and recover a known task in a fresh session before retiring the old copy.

## Updating a file-based pilot

Keep existing staff, custom skills, decisions and memory. Copy the new company README into the private company only if it is missing, replacing the company name token. To assign knowledge review, add Management/Knowledge-Stewardship to the authorized employee’s enabled skills. Include the corresponding procedure with the shared skill library. Do not initialize again. If you use the optional local inbox, preserve its ignored logs separately as described in the [operator guide](Pilot.md).

## Earlier layouts

Existing companies and the three historical examples can retain their old layout. The optional checker still reads earlier root Config/Company.toml records. Do not initialize over them. Converting is a separate, approved operation. There is no automatic migration.

1. Back up the entire workspace and verify the inventory. Work on a private copy with writes frozen. Keep the original unchanged for rollback. Inventory customized policies, skills, adapters, chart notes and task references.
2. In a separate clean copy, create a single Company folder. Preserve the former Company contents and move Config, Projects, Reports and Archive inside it. Map Shared material to Knowledge. Preserve both versions where filenames collide. Add missing standard folders and TaskIndex.md from the starter. Keep initialized false during reconciliation.
3. Map each old registry path to Employees/<EMP-ID>. Separate nested staff before moving parent records. Preserve UUIDs, employee settings and personal memory. Move team knowledge to stable Teams/<TEAM-ID> folders, preserving attribution. Reconcile departments with the founder.
4. Map former management edges to positions and create approved appointments and memberships. Preserve original evidence. Use the migration time for newly confirmed appointments when earlier dates are unknown. Record the mapping in History.md. Review policies, aliases, AGENTS.md and custom skills. Keep unrelated specialist project files under Workspace and preserve prior report links or record redirects.
5. Reconcile existing project and task IDs with the index. Preserve historical IDs and links. Resolve conflicts before issuing new numbers. Verify authority, active owners, every manager chain, charts, project memory and at least one previous report against the backup. Set initialized true last. On any mismatch return to the original and reconcile before resuming.
