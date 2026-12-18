"""Exercise synthetic records in temporary folders. No live model calls."""
import shutil
from pathlib import Path
from uuid import uuid4
from tempfile import TemporaryDirectory
from unittest import TestCase
from company import ROOT, check, read, select, start

test = TestCase()
with TemporaryDirectory() as tmp:
    workspace = Path(tmp)
    root = workspace / "studio"
    for folder in ("Agents", "Company", "Config", "Projects", "Skills", "Adapters"):
        shutil.copytree(ROOT / folder, root / folder)
    test.assertEqual(check(root), 9)
    shutil.copyfile(ROOT / "README.md", root / "README.md")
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
    print("Passed chart refresh, setup, transfer, cycle, binding, override, privacy, retry and offline recovery checks.")
