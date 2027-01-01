# Optional memory assessment

Run on demand by the owner or an authorized employee. No scheduling, installation, model, network or background service. This folder can be copied into a private workspace or removed as a unit. Nothing in normal operations depends on it. Use Python 3.11+ for the commands below, from this folder. The handoff exercise also works by hand.

## Check selected records

Use an authorized, stable local copy. Select only permitted records. The root must allow metadata checks for local links; use a smaller isolated copy if needed. Example from `Tools/Memory-Assessment` in a private workspace:

```sh
python3 -B memory_check.py --root ../../Company Employees/EMP-0001/MEMORY.md Knowledge/MEMORY.md Knowledge/Index.md
```

Provide filenames relative to the selected root, including expected files that may be missing. The checker reads only the named Markdown records. It flags absent or empty inputs, missing local targets, simple heading fragments, review markers such as `Pending review` and due `Next review: YYYY-MM-DD` dates (also the final date column of Index.md). It uses the operator's local date. An unselected anchor target needs a separate authorized check. It ignores remote links and fenced examples. Complex Markdown, prose references and semantic staleness require human judgment.

Exit 0 means no structural findings in the selected inputs, 1 means inspect findings, 2 means invalid usage. File and line references may themselves be private. No automatic edits or approvals. A clean result cannot reveal an omitted fact.

**Agent instructions:** confirm authority, scope and the requested records. If assigned an audit, use its existing task. Run only the authorized check. Report revision, scope, findings, unknowns and suggested reviewer privately. Do not fetch missing sources, broaden access, change records, send messages or launch another agent as part of this check.

## Exercise a clean handoff

An evaluator keeps [the protocol and answer key](Scenarios/Evaluator.md) private. Give each successor only one command's stdout in an independent clean context:

```sh
python3 -B memory_check.py --packet baseline
python3 -B memory_check.py --packet captured
python3 -B memory_check.py --packet revised
```

Each packet contains three fictional records and the same questions. Without Python, combine the three Markdown files from one fixture directory and `Scenarios/Questions.md`. The input budget is 2,048 UTF-8 bytes per packet, including questions. Do not show the repository, other packets, cached responses or scoring key. No actual company data is needed.

For offline regression tests run `python3 -B -m unittest discover -s Tests`. These tests check the checker and packet construction. They cannot establish that a human or model learned or recovered the intended information.
