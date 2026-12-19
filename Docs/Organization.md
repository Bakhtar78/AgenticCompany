# Grow from a skill to a team

First assign an existing skill. Add one reusable procedure when a capability is missing. Request a hire only when repeated work needs independent ownership. Use Framework/Templates/Report/Hiring-Request.md. Record the founder’s explicit approval or rejection.

## Hire and change roles

Allocate the next unused EMP number and a fresh UUID. Copy Framework/Templates/Agent, fill in all four files and register the active manager. Include the ID in folder names for duplicate titles. Record promotions, skill changes and reconfiguration in Company/History.md. Preserve identity on every change.

## Transfer and offboard

Move the entire role folder into the receiving manager’s Team folder. Update registry paths for all descendants and reports_to for the transferred lead. Run the registry check below before handing off work. Reassign work and reports before suspension. Reactivate by recorded authorization or retire permanently, revoke host access and archive records with a resolvable path. Never recycle personnel numbers.

## Refresh reporting lines

After any approved registry edit run `python3 Tools/company.py check` from the company root. The command validates the company first, then updates the active reporting lines in Company/Structure.md and any marked chart in README.md. Only the text between the company-chart markers is managed. Keep notes outside the markers. In an older workspace with a hand-written diagram, remove the obsolete diagram after reviewing the generated one.

Use `python3 Tools/company.py check --verify` in read-only environments. It fails if the chart is missing or stale. There is no background watcher.
