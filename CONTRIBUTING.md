# Contributing

Use English and fictional data. Keep real records outside this repository. For a change to the operating rules, rehearse [setup](Docs/Getting-Started.md), [a vacancy](Docs/Organization.md) and [delegation](Docs/Workflows.md) in a disposable private copy. Report any manual steps or untested assumptions.

When changing the optional helper, also run the existing offline checks from a fresh template with Python 3.11 or newer.

```sh
python3 Tools/company.py check --verify
python3 Tools/test_studio.py
```

Keep historical training records isolated and include a reproducible case for each defect.
