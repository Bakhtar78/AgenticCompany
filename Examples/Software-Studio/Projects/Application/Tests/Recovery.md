# APP-01 · Recovery rehearsal

Use synthetic note N-42, revision 7, body “Cloud atlas”. Start with no local or server row. Swift owns the iOS observations, Droid owns Android and Nova reconciles differences. These are expected results only.

| Action | Required result | iOS | Android |
| --- | --- | --- | --- |
| Save offline and commit locally | One note and one queued revision. Show “Saved on this device”. | Untested | Untested |
| Terminate the app or kill the process, then reopen | Recover N-42 exactly once. Keep the queue entry. | Untested | Untested |
| Connect and lose the acknowledgement after server commit | Retain the queue entry. Never show “Synced” yet. | Untested | Untested |
| Repeat the identical request | One server row, one local note and no queued retry after acknowledgement. Show “Synced”. | Untested | Untested |
| Submit different content at revision 7 | Expect 409. Preserve the previous record and surface the conflict. | Untested | Untested |

Attach build, OS, observed counts and sanitized evidence before changing any result. Send mismatches to Forge and retain the founder review gate on WEB-01.
