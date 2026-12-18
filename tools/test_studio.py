"""Exercise synthetic records in temporary folders. No live model calls."""
import shutil
from pathlib import Path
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
    new = workspace / "new"
    test.assertEqual(start(new, 'New "Studio"'), 1)
    test.assertFalse((new / "Projects/Website").exists())
    with test.assertRaises(FileExistsError):
        start(new, "Existing")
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
    registry.write_text(changed.replace('"FOUNDER"', '"EMP-0008"'))
    with test.assertRaises(ValueError):
        check(root)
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
    print("Passed setup, transfer, cycle, binding, override, privacy, retry and offline recovery checks.")
