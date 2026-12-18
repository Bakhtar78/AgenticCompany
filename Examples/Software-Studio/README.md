# Papertrail Studio · Nine employees

A notebook team wants a website promise that both mobile clients can keep. The exercise traces direct founder feedback through a coordinator, two nested engineering teams and technical review. All data is fictional.

1. Ask Muse to compare [two labels](Projects/Website/Reports/WEB-01.md). What can the user infer after an offline save?
2. Ask Forge to reconcile [APP-01](Projects/Application/Reports/APP-01.md) with the [API contract](Projects/Application/Architecture/API.md). Ask Nova to compare iOS and Android using the [recovery matrix](Projects/Application/Tests/Recovery.md).
3. As Atlas, review what happens when the same revision arrives twice. As Orion, return the remaining decision to the founder. Pixel must wait for approved wording.

## Answer key

A durable write permits “Saved on this device”. Only a server acknowledgement permits “Synced”. Retry the same note ID and revision. A different body at that revision must raise a conflict. The expected behavior still requires device tests and the founder has not approved the wording.

## Reporting lines

<!-- company-chart:start -->
```mermaid
flowchart TD
  FOUNDER["Founder"]
  FOUNDER --> EMP-0001["EMP-0001 · Orion · Chief of Staff"]
  EMP-0001 --> EMP-0002["EMP-0002 · Atlas · CTO"]
  EMP-0001 --> EMP-0003["EMP-0003 · Forge · Software Engineer"]
  EMP-0001 --> EMP-0004["EMP-0004 · Muse · Creative Director"]
  EMP-0003 --> EMP-0005["EMP-0005 · Nexus · Backend Developer"]
  EMP-0003 --> EMP-0006["EMP-0006 · Pixel · Frontend Developer"]
  EMP-0003 --> EMP-0007["EMP-0007 · Nova · Mobile Developer"]
  EMP-0007 --> EMP-0008["EMP-0008 · Swift · iOS Developer"]
  EMP-0007 --> EMP-0009["EMP-0009 · Droid · Android Developer"]
```
<!-- company-chart:end -->
