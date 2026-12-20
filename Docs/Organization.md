# Replace a manager without moving the team

Use a disposable company created from [setup](Getting-Started.md). All IDs below are fictional. The [operating rules](../Framework/Operations.md#organization) define authority and the records required for real changes.

Assume the founder has approved a production department and a design team. Copy Framework/Templates/Unit into Departments/DEP-0001 and Teams/TEAM-0001. Fill both profiles. Append these tables to Registry.toml. The existing empty tables stay in place.

```toml
[departments.DEP-0001]
name = "Production"
lead = "POS-0001"

[teams.TEAM-0001]
name = "Design"
department = "DEP-0001"
lead = "POS-0002"

[positions.POS-0002]
title = "Design lead"
reports_to = "POS-0001"

[positions.POS-0003]
title = "Designer"
reports_to = "POS-0002"
```

Both new seats are vacant. POS-0003 still reports to POS-0002. Its requests escalate to the holder of POS-0001 during the vacancy.

After a simulated hire, create Employees/EMP-0002 from the Agent template and fill its four files. Record the approval in Decisions.md under a Hire 02 heading. Use a new UUID and the actual start time in practice. For the dated drill assume an organization founded before April 2026.

```toml
[employees.EMP-0002]
name = "Morgan"
uuid = "4719c770-26a6-42db-8857-2ce27ebd1062"
status = "active"

[appointments.APT-0002]
employee = "EMP-0002"
position = "POS-0002"
start = "2026-04-01T09:00:00Z"
end = ""
authority = "Decisions.md#hire-02"

[memberships.MEM-0001]
employee = "EMP-0002"
unit = "TEAM-0001"
start = "2026-04-01T09:00:00Z"
end = ""
authority = "Decisions.md#hire-02"
```

**Handoff drill.** Record an approved departure, hand off any work and set EMP-0002 to retired. End APT-0002 and MEM-0001 at the departure time. Leave the seat vacant, then use a new employee, appointment and membership for a successor. Update History.md and the chart after each change. Recover the old lead from APT-0002 and the current roster from open memberships. Neither the team memory nor an employee path moves.
