"""Offline workspace checks and one-person setup. Python 3.11+."""
import argparse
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


def refresh(root, block, verify):
    changes = {}
    for path in (root / "Company/Structure.md", root / "README.md"):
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
        raise ValueError("Stale chart. Run python3 tools/company.py check")
    for path, result in changes.items():
        path.write_text(result, encoding="utf-8")


def check(root, verify=False, library=None):
    root = root.resolve()
    library = (library or root).resolve()
    for folder in ("Config", "Company", "Agents", "Projects", "Templates"):
        for file in (root / folder).rglob("*.toml"):
            read(file)
    staff = read(root / "Company/Registry.toml")["employees"]
    cfg = read(root / "Config/Company.toml")
    catalog = read(root / "Config/Models.toml")
    models = catalog["models"]
    for entry in models.values():
        require(entry["provider"] in catalog["providers"], "Missing provider")
    require(cfg["defaults"]["default_model"] in models, "Invalid default")
    require(set(cfg["policy"]["private_models"]) <= models.keys(), "Invalid private alias")
    company = cfg["company"]
    # Existing workspaces predate the flag. Never treat them as new templates.
    ready = company.get("initialized", True)
    require(isinstance(ready, bool), "Expected a boolean initialized flag")
    if not ready:
        require(not staff and all(company[k] == "" for k in ("name", "id", "default_agent")),
                "Incomplete setup. Recover existing records before continuing.")
        for folder in ("Agents", "Projects"):
            require(not any(p.name != ".gitkeep" for p in (root / folder).iterdir()),
                    "Uninitialized workspace contains operational records")
        return 0
    require(company["name"].strip() and company["id"].strip(), "Missing company identity")
    active = {k for k, v in staff.items() if v["status"] == "active"}
    require(cfg["company"]["default_agent"] in active, "Inactive coordinator")
    ids, paths = set(), set()
    for key, row in staff.items():
        uid = UUID(row["uuid"])
        folder = (root / row["path"]).resolve()
        require(folder.is_relative_to(root.resolve()) and folder not in paths, "Invalid path")
        require(re.fullmatch(r"EMP-[0-9]{4,}", key) and uid not in ids, "Invalid identity")
        ids.add(uid)
        paths.add(folder)
        require(row["status"] in {"active", "suspended", "retired", "archived"}, key)
        for file in ("Profile.md", "Instructions.md", "Config.toml", "MEMORY.md"):
            require((folder / file).is_file(), str(folder / file))
        role = read(folder / "Config.toml")
        require(role["employee_id"] == key, "Mismatched ID")
        aliases = [role["model"]["default"], *role["fallback"]["models"]]
        if "routing" in role:
            aliases.append(role["routing"]["private_only"])
        require(set(aliases) <= models.keys(), "Invalid model alias")
        for skill in role["skills"]["enabled"]:
            path = (library / "Skills" / skill / "SKILL.md").resolve()
            require(path.is_relative_to(library / "Skills") and path.is_file(), skill)
        seen = {key}
        parent = row["reports_to"]
        while parent != "FOUNDER":
            require(parent not in seen and parent in staff, "Invalid reporting chain")
            require(key not in active or parent in active, "Inactive manager")
            seen.add(parent)
            parent = staff[parent]["reports_to"]
    for project in (root / "Projects").glob("*/Config.toml"):
        require(read(project)["owner"] in active, "Inactive project owner")
    refresh(root, chart(staff, active), verify)
    return len(active)


EXAMPLES = ("Solo-Company", "Small-Startup", "Software-Studio")


def initialize(root, name, mission, agent="Coordinator", role="Chief of Staff"):
    """Build and validate the first employee before committing the ready flag."""
    root = root.resolve()
    fields = [value.strip() for value in (name, mission, agent, role)]
    require(all(v and v.isprintable() for v in fields), "Use nonempty single-line values")
    name, mission, agent, role = fields
    settings = root / "Config/Company.toml"
    require(read(settings)["company"].get("initialized") is False,
            "Company already initialized or missing explicit setup flag")
    for folder in ("Agents", "Projects", "Company", "Config", "Shared"):
        require(not (root / folder).is_symlink(), "Refusing linked workspace folder")
    check(root, verify=True)
    original = settings.read_text(encoding="utf-8")
    registry = root / "Company/Registry.toml"
    require(registry.read_text().strip() == "[employees]", "Review the existing registry")
    require(not settings.is_symlink() and not registry.is_symlink(), "Refusing linked settings")
    staff_id, company_id = str(uuid4()), str(uuid4())
    quote = lambda value: json.dumps(value, ensure_ascii=False)
    folder = "Agents/EMP-0001"
    files = {
        "Company/Profile.md": f"# {name}\n\n{mission}",
        "Company/History.md": f"# History\n\nFounder established {name} and appointed EMP-0001 as {role}.",
        "Company/Decisions.md": "# Decisions\n\nRecord the decision maker, scope and evidence.",
        "Company/Roadmap.md": "# Roadmap\n\nDefine the first milestone and its acceptance test.",
        "Shared/MEMORY.md": "# Company memory",
        "Shared/Tasks.md": "# Cross-project dependencies",
        f"{folder}/Profile.md": f"# {agent} · EMP-0001\n\n{role} at {name}. Work toward this mission.\n\n{mission}",
        f"{folder}/Instructions.md": f"# {role}\n\nPlan work with the founder. Follow Company/Policies.md. Record evidence and surface decisions for review. Delegate only to active employees.",
        f"{folder}/MEMORY.md": "# Personal memory\n\nRecord verified lessons with their task IDs.",
        f"{folder}/Config.toml": '''employee_id = "EMP-0001"
[model]
default = "general"
[skills]
enabled = ["Management/Project-Planning", "Management/Report-Writing", "Management/Task-Delegation"]
[fallback]
enabled = false
models = []''',
        "Company/Registry.toml": f'''[employees."EMP-0001"]
uuid = "{staff_id}"
name = {quote(agent)}
role = {quote(role)}
path = "{folder}"
reports_to = "FOUNDER"
status = "active"''',
    }
    # Keep founder preferences and any additional TOML tables intact.
    options = {"initialized": "true", "id": quote(company_id), "name": quote(name),
               "default_agent": '"EMP-0001"'}
    lines = original.splitlines()
    section = ""
    for i, line in enumerate(lines):
        if line.strip().startswith("["):
            section = line.split("#", 1)[0].strip()
        key = line.partition("=")[0].strip()
        if section == "[company]" and key in options:
            lines[i] = f"{key} = {options.pop(key)}"
    require(not options, "Restore the four standard [company] fields")
    files["Config/Company.toml"] = "\n".join(lines)
    with TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp)
        for path, data in files.items():
            dest = stage / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(data + "\n", encoding="utf-8")
        shutil.copyfile(root / "Config/Models.toml", stage / "Config/Models.toml")
        check(stage, library=root)
        final = ["Company/Registry.toml", "Config/Company.toml"]
        additions = ["Company/Structure.md"] + [path for path in files if path not in final]
        for path in additions:
            require(not (root / path).exists() and not (root / path).is_symlink(),
                    f"Existing file would be lost: {path}")
        require(settings.read_text(encoding="utf-8") == original, "Settings changed")
        # A concurrent initializer cannot claim the same employee folder.
        (root / folder).mkdir()
        for path in additions + final:
            (stage / path).replace(root / path)
    return check(root)


def start(root, name, mission="Define the first objective with the founder."):
    """Keep the original separate-directory command for pristine templates."""
    root = root.resolve()
    require(not root.is_relative_to(ROOT) and name.strip(), "Use a new sibling folder and name")
    require(check(ROOT, verify=True) == 0, "Start from a pristine template")
    root.mkdir(exist_ok=False)
    for folder in ("Templates", "Skills", "Adapters", "Docs", "Shared/Knowledge"):
        shutil.copytree(ROOT / folder, root / folder)
    for file in ("AGENTS.md", ".gitignore", ".env.example", "SECURITY.md",
                 "Company/Policies.md", "Company/Model-Policy.md", "Company/Registry.toml",
                 "Config/Company.toml", "Config/Models.toml", "tools/company.py"):
        (root / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / file, root / file)
    for directory in ("Agents", "Projects", "Archive", "Reports/Technical", "Reports/Reviews", "Reports/Management"):
        (root / directory).mkdir(parents=True)
        (root / directory / ".gitkeep").touch()
    (root / "README.md").write_text(f"# {name}\n\n[Reporting lines](Company/Structure.md) · [First task](Docs/Getting-Started.md)\n")
    return initialize(root, name, mission)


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
    args = commands.parse_args()
    try:
        if args.action == "check":
            target = ROOT / "Examples" / args.example if args.example else ROOT
            count = check(target, args.verify, ROOT)
        elif args.action == "init":
            count = initialize(ROOT, args.name, args.mission, args.agent, args.role)
        else:
            count = start(args.destination, args.name)
    except (ValueError, KeyError, OSError) as exc:
        commands.error(str(exc))
    if count:
        print("Validated active employees:", count)
    else:
        print("Uninitialized template. Ready for setup.")
