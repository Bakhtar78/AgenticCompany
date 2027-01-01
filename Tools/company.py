"""Offline workspace checks and one-person setup. Python 3.11+."""
import argparse
from datetime import datetime, timezone
import json
import re
import shutil
from tempfile import TemporaryDirectory
import tomllib
from pathlib import Path
from uuid import UUID, uuid4

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def select(catalog, choices, privacy, allowed, visited):
    """Simulate policy filtering without contacting any provider."""
    require(privacy in ("local_only", "private", "public"), "Unknown boundary")
    for alias in choices:
        model = catalog["models"][alias]
        provider = catalog["providers"][model["provider"]]
        kind = provider["type"]
        if privacy != "public" and alias not in allowed:
            continue
        if privacy == "local_only" and kind != "local":
            continue
        if privacy == "private" and kind not in ("local", "self_hosted"):
            continue
        target = (provider["base_url"].rstrip("/"), model["model"])
        if target not in visited:
            visited.add(target)
            return alias
    raise ValueError("No unused permitted destination")


BEGIN = "<!-- company-chart:start -->"
END = "<!-- company-chart:end -->"


def chart(staff, active):
    lines = ["```mermaid", "flowchart TD", '  FOUNDER["Founder"]']
    for key in sorted(active):
        row = staff[key]
        label = " · ".join([key, row["name"], row["role"]])
        # Keep labels on one line and escape Mermaid delimiters.
        label = re.sub(r'["#<>&`]', lambda m: f"#{ord(m[0])};", " ".join(label.split()))
        lines.append(f'  {row["reports_to"]} --> {key}["{label}"]')
    return "\n".join([BEGIN, *lines, "```", END])


def refresh(root, block, verify, pilot=False):
    changes = {}
    paths = [root / "Structure.md"] if pilot else [root / "Company/Structure.md", root / "README.md"]
    for path in paths:
        require(not path.is_symlink(), f"Refusing symlink: {path}")
        original = path.read_text(encoding="utf-8") if path.exists() else ""
        if BEGIN in original or END in original:
            require(original.count(BEGIN) == original.count(END) == 1
                    and original.index(BEGIN) < original.index(END), f"Invalid chart markers: {path}")
            result = original.split(BEGIN)[0] + block + original.split(END)[1]
        elif path.name == "README.md":
            continue
        else:
            # Upgrade the original one-person starter without discarding custom notes.
            old = "EMP-0001 reports to the founder."
            content = original.rstrip() or "# Reporting lines"
            if content == "# Reporting lines\n\n" + old:
                content = "# Reporting lines"
            result = content + "\n\n" + block + "\n"
        if result != original:
            changes[path] = result
    if verify and changes:
        raise ValueError("Stale chart. Run python3 Tools/company.py check")
    for path, result in changes.items():
        path.write_text(result, encoding="utf-8")


WORKSPACE = ("Employees", "Teams", "Departments", "Projects", "Knowledge", "Config", "Reports", "Archive")
LEGACY = ("Agents", "Projects", "Shared", "Reports", "Archive", "Company", "Config")


def company_folder(root):
    # Discover one private copy without looking inside training or template folders.
    legacy = (root / "Config/Company.toml").is_file()
    reserved = {"Framework", "Docs", "Tools", "Examples", *LEGACY}
    if not legacy:
        reserved.remove("Company")
    folders = [p for p in root.iterdir()
               if p.name not in reserved
               and not p.name.startswith(".") and p.is_dir()
               and ((p / "Registry.toml").exists() or (p / "Config/Company.toml").exists()
                    or (p / "Employees").exists())]
    require(len(folders) <= 1, "Multiple company folders")
    if legacy:
        require(not folders and not (root / "Company/Config").exists(), "Mixed workspace layouts")
    if folders:
        folder = folders[0]
        require(not folder.is_symlink() and (folder / "Registry.toml").is_file()
                and all((folder / d).is_dir() and not (folder / d).is_symlink() for d in WORKSPACE),
                "Incomplete company folder")
        require(not any((root / d).exists() for d in LEGACY if d != folder.name),
                "Mixed workspace layouts")
        return folder


def pristine(root):
    occupied = [key for key in LEGACY if (root / key).exists() or (root / key).is_symlink()]
    require(not occupied and company_folder(root) is None, "Existing or incomplete workspace")
    templates = root / "Framework/Templates"
    starter = templates / "Company"
    require(read(starter / "Config/Company.toml")["company"]["initialized"] is False,
            "Expected an uninitialized starter")
    for path in templates.rglob("*.toml"):
        read(path)
    for name in (*WORKSPACE, "Registry.toml", "Policies.md", "Model-Policy.md",
                 "Config/Models.toml", "TaskIndex.md", "Knowledge/Index.md",
                 "Knowledge/Company-Standards.md"):
        require((starter / name).exists(), name)


def position_chart(registry, active, root):
    positions = registry["positions"]
    holders = {}
    for entry in registry["appointments"].values():
        seat, employee = entry["position"], entry["employee"]
        require(seat in positions and employee in registry["employees"], "Unknown appointment")
        if not entry["end"]:
            require(employee in active and seat not in holders, "Invalid seat holder")
            holders[seat] = employee
    require(len(holders) == len(active) and set(holders.values()) == active, "Invalid appointments")
    units = {**registry["departments"], **registry["teams"]}
    for key, unit in units.items():
        group = "Teams" if key in registry["teams"] else "Departments"
        require(unit["lead"] in positions and (root / group / key).is_dir(), "Invalid unit")
        if "department" in unit:
            require(unit["department"] in registry["departments"], "Invalid department")
    for entry in registry["memberships"].values():
        require(entry["unit"] in units and entry["employee"] in registry["employees"], "Invalid membership")
        require(entry["end"] or entry["employee"] in active, "Inactive member")
    rows = {}
    for seat, pos in positions.items():
        require(re.fullmatch(r"POS-[0-9]{4,}", seat), "Invalid position")
        rows[seat] = dict(name=holders.get(seat, "Vacant"), role=pos["title"], reports_to=pos["reports_to"])
    return rows


def check(root, verify=False, library=None):
    root = root.resolve()
    library = (library or root).resolve()
    folder = company_folder(root)
    if folder:
        root = folder
    elif not (root / "Config/Company.toml").exists():
        require(root == library, "Missing workspace configuration")
        pristine(root)
        return 0
    skills = library / "Framework/Skills"
    if not skills.is_dir():
        skills = library / "Skills"
    if not folder:
        for directory in ("Config", "Company", "Agents", "Projects"):
            for file in (root / directory).rglob("*.toml"):
                read(file)
    registry = read(root / ("Registry.toml" if folder else "Company/Registry.toml"))
    staff = registry["employees"]
    cfg = read(root / "Config/Company.toml")
    catalog = read(root / "Config/Models.toml")
    models = catalog["models"]
    for entry in models.values():
        require(entry["provider"] in catalog["providers"], "Missing provider")
    require(cfg["defaults"]["default_model"] in models, "Invalid default")
    require(set(cfg["policy"]["private_models"]) <= models.keys(), "Invalid private alias")
    company = cfg["company"]
    # Existing workspaces predate the flag. Never treat them as new templates.
    ready = company.get("initialized", not folder)
    require(isinstance(ready, bool), "Expected a boolean initialized flag")
    if not ready:
        require(not folder, "Incomplete setup")
        require(not staff and all(company[k] == "" for k in ("name", "id", "default_agent")),
                "Incomplete setup. Recover existing records before continuing.")
        for folder in ("Agents", "Projects"):
            require(not any(p.name != ".gitkeep" for p in (root / folder).iterdir()),
                    "Uninitialized workspace contains operational records")
        return 0
    require(company["name"].strip() and company["id"].strip(), "Missing company identity")
    active = {k for k, v in staff.items() if v["status"] == "active"}
    require(cfg["company"]["default_agent"] in active, "Inactive coordinator")
    if folder:
        UUID(company["id"])
        require({d.name for d in (root / "Employees").iterdir() if d.is_dir()} == set(staff),
                "Employee folders and registry disagree")
    ids, paths = set(), set()
    for key, row in staff.items():
        uid = UUID(row["uuid"])
        path = (root / "Employees" / key if folder else root / row["path"]).resolve()
        require(path.is_relative_to(root.resolve()) and path not in paths, "Invalid path")
        require(re.fullmatch(r"EMP-[0-9]{4,}", key) and uid not in ids, "Invalid identity")
        ids.add(uid)
        paths.add(path)
        require(row["status"] in {"active", "suspended", "retired", "archived"}, key)
        for file in ("Profile.md", "Instructions.md", "Config.toml", "MEMORY.md"):
            require((path / file).is_file(), str(path / file))
        role = read(path / "Config.toml")
        require(role["employee_id"] == key, "Mismatched ID")
        aliases = [role["model"]["default"], *role["fallback"]["models"]]
        if "routing" in role:
            aliases.append(role["routing"]["private_only"])
        require(set(aliases) <= models.keys(), "Invalid model alias")
        for skill in role["skills"]["enabled"]:
            procedure = (skills / skill / "SKILL.md").resolve()
            require(procedure.is_relative_to(skills) and procedure.is_file(), skill)
    rows = position_chart(registry, active, root) if folder else staff
    for key, row in rows.items():
        seen = {key}
        parent = row["reports_to"]
        while parent != "FOUNDER":
            require(parent not in seen and parent in rows, "Invalid reporting chain")
            require(folder or key not in active or parent in active, "Inactive manager")
            seen.add(parent)
            parent = rows[parent]["reports_to"]
    for project in (root / "Projects").glob("*/Config.toml"):
        require(read(project)["owner"] in active, "Inactive project owner")
    refresh(root, chart(rows, rows if folder else active), verify, pilot=bool(folder))
    return len(active)


EXAMPLES = ("Solo-Company", "Small-Startup", "Software-Studio")


def initialize(root, name, mission, agent="Coordinator", role="Chief of Staff"):
    """Validate a staged company before installing operational directories."""
    root = root.resolve()
    fields = [value.strip() for value in (name, mission, agent, role)]
    require(all(v and v.isprintable() for v in fields), "Use nonempty single-line values")
    name, mission, agent, role = fields
    pristine(root)
    values = dict(company=name, mission=mission, employee=agent, role=role,
                  company_uuid=str(uuid4()), employee_uuid=str(uuid4()),
                  start=datetime.now(timezone.utc).isoformat())
    with TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp)
        target = stage / "Company"
        shutil.copytree(root / "Framework/Templates/Company", target)
        for file in target.rglob("*"):
            if file.suffix not in {".toml", ".md"}:
                continue
            def fill(match):
                value = values[match[1]]
                return json.dumps(value, ensure_ascii=False)[1:-1] if file.suffix == ".toml" else value
            content = re.sub(r"{{(\w+)}}", fill, file.read_text(encoding="utf-8"))
            if file == target / "Config/Company.toml":
                content = content.replace("initialized = false", "initialized = true", 1)
            file.write_text(content, encoding="utf-8")
        check(stage, library=root)
        pristine(root)
        destination = root / "Company"
        destination.mkdir()
        # A partial install must stay uninitialized until the final move.
        for item in sorted(target.iterdir(), key=lambda p: p.name == "Config"):
            item.rename(destination / item.name)
    return check(root)


def start(root, name, mission="Define the first objective with the founder.",
          agent="Coordinator", role="Chief of Staff"):
    """Build a self-contained private workspace without the practice companies."""
    root = root.resolve()
    require(not root.is_relative_to(ROOT), "Use a new folder outside the framework")
    require(not root.exists(), "Destination already exists")
    pristine(ROOT)
    with TemporaryDirectory(dir=root.parent) as tmp:
        stage = Path(tmp)
        for folder in ("Framework", "Docs"):
            shutil.copytree(ROOT / folder, stage / folder)
        for file in ("AGENTS.md", ".gitignore", ".env.example", "SECURITY.md",
                     "PRINCIPLES.md", "ROADMAP.md", "Tools/company.py", "Tools/pilot.py", "Tools/README.md",
                     "Tools/notice.py", "Tools/mail-listener.mjs", "Tools/opencode-mail.ts"):
            (stage / file).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / file, stage / file)
        count = initialize(stage, name, mission, agent, role)
        (stage / "README.md").write_text(
            f"# {name}\n\n[Reporting lines](Company/Structure.md) · "
            "[First task](Docs/Getting-Started.md#first-assignment)\n", encoding="utf-8")
        root.mkdir()
        for item in stage.iterdir():
            item.rename(root / item.name)
        return count


if __name__ == "__main__":
    commands = argparse.ArgumentParser()
    actions = commands.add_subparsers(dest="action", required=True)
    validate = actions.add_parser("check")
    validate.add_argument("--verify", action="store_true", help="Reject stale charts without writing")
    validate.add_argument("--example", choices=EXAMPLES)
    init = actions.add_parser("init", help="Initialize this workspace once")
    init.add_argument("name")
    init.add_argument("--mission", required=True)
    init.add_argument("--agent", default="Coordinator")
    init.add_argument("--role", default="Chief of Staff")
    setup = actions.add_parser("start", help="Create a separate one-person company")
    setup.add_argument("destination", type=Path)
    setup.add_argument("name")
    setup.add_argument("--mission", default="Define the first objective with the founder.")
    setup.add_argument("--agent", default="Coordinator")
    setup.add_argument("--role", default="Chief of Staff")
    args = commands.parse_args()
    try:
        if args.action == "check":
            target = ROOT / "Examples" / args.example if args.example else ROOT
            count = check(target, args.verify, ROOT)
        elif args.action == "init":
            count = initialize(ROOT, args.name, args.mission, args.agent, args.role)
        else:
            count = start(args.destination, args.name, args.mission, args.agent, args.role)
    except (ValueError, KeyError, OSError) as exc:
        commands.error(str(exc))
    if count:
        print("Validated active employees:", count)
    else:
        print("Uninitialized template. Ready for setup.")
