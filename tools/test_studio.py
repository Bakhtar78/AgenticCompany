"""Exercise synthetic records in temporary folders. No live model calls."""
import shutil
import csv
import subprocess
import sys
from pathlib import Path
from uuid import uuid4
from tempfile import TemporaryDirectory
from unittest import TestCase
from company import ROOT, check, read, select, start

test = TestCase()
with TemporaryDirectory() as tmp:
    workspace = Path(tmp)
    test.assertEqual(check(ROOT, verify=True), 0)
    identities = set()
    for example, expected in (("Solo-Company", 1), ("Small-Startup", 4), ("Software-Studio", 9)):
        demo = ROOT / "Examples" / example
        test.assertEqual(check(demo, verify=True, library=ROOT), expected)
        for record in read(demo / "Company/Registry.toml")["employees"].values():
            test.assertNotIn(record["uuid"], identities)
            identities.add(record["uuid"])
    cases = ROOT / "Examples"
    with (cases / "Solo-Company/Projects/Friday-Issue/Inputs.csv").open() as data:
        rows = list(csv.DictReader(data))
        test.assertEqual(max(rows, key=lambda x: int(x["unique_clicks"]) / int(x["delivered"]))["topic"],
                         "Illustrated books")
        test.assertEqual(max(rows, key=lambda x: int(x["unique_clicks"]))["topic"], "Mystery")
    with (cases / "Small-Startup/Projects/Saturday-Pickup/Inputs.csv").open() as data:
        carry = 0
        counts = []
        for slot in csv.DictReader(data):
            capacity = int(slot["base_capacity"]) + carry
            demand = int(slot["requests"])
            served = min(capacity, demand)
            counts.append((served, demand - served))
            carry = capacity - served
        test.assertEqual(counts, [(10, 0), (14, 1), (12, 2)])
    blank = workspace / "template"
    for folder in ("Agents", "Company", "Config", "Projects", "Skills", "Examples", "Templates"):
        shutil.copytree(ROOT / folder, blank / folder)
    (blank / "Shared").mkdir()
    (blank / "tools").mkdir()
    shutil.copyfile(ROOT / "tools/company.py", blank / "tools/company.py")

    def run(*args, ok=True):
        result = subprocess.run([sys.executable, "-B", "tools/company.py", *args],
                                cwd=blank, capture_output=True, text=True)
        test.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    run("check", "--verify")
    run("init", " ", "--mission", "Trial", ok=False)
    conflict = blank / "Company/Profile.md"
    conflict.write_text("Preserve")
    run("init", "Trial", "--mission", "Pilot", ok=False)
    test.assertEqual(conflict.read_text(), "Preserve")
    conflict.unlink()
    partial = blank / "Agents/Unfinished"
    partial.mkdir()
    run("init", "Trial", "--mission", "Pilot", ok=False)
    partial.rmdir()
    # A broken example must never prevent an independent workspace from starting.
    (blank / "Examples/Solo-Company/Config/Company.toml").write_text("bad = ")
    run("init", 'Atlas "North"', "--mission", "Prepare field guides", "--agent", "June", "--role", "Editor")
    run("check", "--verify")
    run("check", "--example", "Solo-Company", "--verify", ok=False)
    config = read(blank / "Config/Company.toml")["company"]
    test.assertIs(config["initialized"], True)
    test.assertEqual(config["name"], 'Atlas "North"')
    test.assertEqual(config["default_agent"], "EMP-0001")
    one = read(blank / "Company/Registry.toml")["employees"]
    test.assertEqual(list(one), ["EMP-0001"])
    test.assertEqual(one["EMP-0001"]["role"], "Editor")
    test.assertNotIn(one["EMP-0001"]["uuid"], identities)
    test.assertIn("Prepare field guides", (blank / "Company/Profile.md").read_text())
    test.assertFalse(list((blank / "Projects").glob("*/Tasks.md")))
    snapshot = {p: p.read_bytes() for p in blank.rglob("*") if p.is_file()}
    run("init", "Replacement", "--mission", "Overwrite", ok=False)
    test.assertEqual(snapshot, {p: p.read_bytes() for p in blank.rglob("*") if p.is_file()})
    root = workspace / "studio"
    shutil.copytree(ROOT / "Examples/Software-Studio", root)
    for folder in ("Skills", "Adapters"):
        shutil.copytree(ROOT / folder, root / folder)
    test.assertEqual(check(root), 9)
    new = workspace / "new"
    test.assertEqual(start(new, 'New "Studio"'), 1)
    test.assertFalse((new / "Projects/Website").exists())
    with test.assertRaises(FileExistsError):
        start(new, "Existing")
    diagram = new / "Company/Structure.md"
    test.assertEqual(diagram.read_text().count(" --> "), 1)
    diagram.write_text(diagram.read_text() + "\nKeep this note.\n")
    snapshot = diagram.read_bytes()
    for number, name in enumerate(("Lead", "Android", "iOS"), 2):
        key = f"EMP-{number:04}"
        boss = "EMP-0001" if number == 2 else "EMP-0002"
        directory = new / "Agents" / name
        shutil.copytree(new / "Templates/Agent", directory)
        config = directory / "Config.toml"
        config.write_text(config.read_text().replace("EMP-REPLACE", key))
        with (new / "Company/Registry.toml").open("a") as out:
            out.write(f'\n[employees."{key}"]\nuuid = "{uuid4()}"\nname = "{name}"\n'
                      f'role = "{name} Developer"\npath = "Agents/{name}"\n'
                      f'reports_to = "{boss}"\nstatus = "active"\n')
    with test.assertRaisesRegex(ValueError, "Stale chart"):
        check(new, verify=True)
    test.assertEqual(diagram.read_bytes(), snapshot)
    test.assertEqual(check(new), 4)
    test.assertEqual(diagram.read_text().count(" --> "), 4)
    test.assertIn("EMP-0002 --> EMP-0004", diagram.read_text())
    test.assertIn("Keep this note.", diagram.read_text())
    test.assertEqual(check(new, verify=True), 4)
    registry = root / "Company/Registry.toml"
    initial = read(registry)["employees"]
    test.assertNotEqual(initial["EMP-0001"]["uuid"],
                        read(new / "Company/Registry.toml")["employees"]["EMP-0001"]["uuid"])
    old = initial["EMP-0007"]["path"]
    target = "Agents/CTO/Team/Mobile-Developer"
    (root / target).parent.mkdir()
    shutil.move(root / old, root / target)
    before, after = registry.read_text().split('[employees."EMP-0007"]')
    changed = (before + '[employees."EMP-0007"]' + after.replace(
        'reports_to = "EMP-0003"', 'reports_to = "EMP-0002"', 1)).replace(old, target)
    registry.write_text(changed)
    test.assertEqual(check(root), 9)
    test.assertEqual(read(registry)["employees"]["EMP-0009"]["uuid"], initial["EMP-0009"]["uuid"])
    for path in (root / "Company/Structure.md", root / "README.md"):
        test.assertIn("EMP-0002 --> EMP-0007", path.read_text())
        test.assertNotIn("EMP-0003 --> EMP-0007", path.read_text())
    previous = (root / "Company/Structure.md").read_bytes()
    registry.write_text(changed.replace('"FOUNDER"', '"EMP-0008"'))
    with test.assertRaises(ValueError):
        check(root)
    test.assertEqual(previous, (root / "Company/Structure.md").read_bytes())
    registry.write_text(changed)
    path = root / "Config/Models.toml"
    path.write_text(path.read_text().replace("replace-coding", "other-engine"))
    test.assertEqual(check(root), 9)
    catalog = read(path)
    permitted = ["private", "local"]
    seen = set()
    test.assertEqual(select(catalog, ["advanced", "coding"], "public", permitted, seen), "advanced")
    test.assertEqual(select(catalog, ["coding"], "public", permitted, set()), "coding")
    test.assertEqual(select(catalog, ["general", "private"], "private", permitted, seen), "private")
    test.assertEqual(select(catalog, ["private", "local"], "local_only", permitted, set()), "local")
    with test.assertRaises(ValueError):
        select(catalog, ["general", "private"], "private", permitted, seen)
    path.write_text(path.read_text().replace("[models.coding]", "[models.renamed]"))
    with test.assertRaises(ValueError):
        check(root)
    report = root / "Projects/Website/Reports/WEB-01.md"
    evidence = report.read_bytes()
    shutil.rmtree(root / "Adapters")
    path.unlink()
    test.assertEqual(report.read_bytes(), evidence)
    test.assertIn("Approval pending", report.read_text())
    test.assertIn("EMP-0004", report.read_text())
    test.assertIn("WEB-01", (root / "Projects/Website/MEMORY.md").read_text())
    test.assertEqual(read(registry)["employees"]["EMP-0004"], initial["EMP-0004"])
    print("Passed initialization, isolation, three examples, chart refresh, setup, transfer, cycle, binding, override, privacy, retry and offline recovery checks.")
