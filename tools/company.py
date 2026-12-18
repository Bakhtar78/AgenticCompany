"""Offline workspace checks and one-person setup. Python 3.11+."""
import argparse
import json
import re
import shutil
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


def check(root, verify=False):
    for file in root.rglob("*.toml"):
        read(file)
    staff = read(root / "Company/Registry.toml")["employees"]
    cfg = read(root / "Config/Company.toml")
    catalog = read(root / "Config/Models.toml")
    models = catalog["models"]
    for entry in models.values():
        require(entry["provider"] in catalog["providers"], "Missing provider")
    require(cfg["defaults"]["default_model"] in models, "Invalid default")
    require(set(cfg["policy"]["private_models"]) <= models.keys(), "Invalid private alias")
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
            path = (root / "Skills" / skill / "SKILL.md").resolve()
            require(path.is_relative_to(root.resolve() / "Skills") and path.is_file(), skill)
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


def start(root, name):
    root = root.resolve()
    require(not root.is_relative_to(ROOT) and name.strip(), "Use a new sibling folder and name")
    root.mkdir(exist_ok=False)
    for folder in ("Templates", "Skills", "Adapters"):
        shutil.copytree(ROOT / folder, root / folder)
    for file in ("AGENTS.md", ".gitignore", ".env.example", "SECURITY.md",
                 "Company/Policies.md", "Company/Model-Policy.md", "Config/Models.toml",
                 "Shared/Knowledge/Company-Standards.md", "Shared/Knowledge/Index.md",
                 "tools/company.py", "Docs/Configuration.md", "Docs/Security.md",
                 "Docs/Organization.md", "Docs/Agents.md", "Docs/Memory.md",
                 "Docs/Model-Routing.md", "Docs/Skills.md", "Docs/Teams.md"):
        (root / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / file, root / file)
    for directory in ("Projects", "Archive", "Reports/Technical", "Reports/Reviews", "Reports/Management"):
        (root / directory).mkdir(parents=True)
        (root / directory / ".gitkeep").touch()

    def write(file, value):
        (root / file).write_text(value + "\n", encoding="utf-8")

    role = "Agents/Chief-of-Staff"
    shutil.copytree(root / "Templates/Agent", root / role)
    write(role + "/Config.toml", (root / role / "Config.toml").read_text().replace(
        "EMP-REPLACE", "EMP-0001").replace("enabled = []",
        'enabled = ["Management/Project-Planning", "Management/Report-Writing"]'))
    write(role + "/Profile.md", "# Coordinator · EMP-0001\n\nPlan work and explain uncertainties.")
    write(role + "/Instructions.md", "# Duties\n\nTrack tasks and return evidence to the founder. Follow Company/Policies.md.")
    write("Company/Registry.toml", f'''[employees."EMP-0001"]
uuid = "{uuid4()}"
name = "Coordinator"
role = "Chief of Staff"
path = "{role}"
reports_to = "FOUNDER"
status = "active"''')
    settings = (ROOT / "Config/Company.toml").read_text().split("[policy]", 1)[1]
    write("Config/Company.toml", f'[company]\nid = "{uuid4()}"\nname = {json.dumps(name, ensure_ascii=False)}\ndefault_agent = "EMP-0001"\n\n[policy]' + settings)
    write("Company/Profile.md", "# " + name + "\n\nDefine your mission, customers and operating limits.")
    for record in ("Company/History", "Company/Roadmap", "Company/Decisions", "Shared/MEMORY", "Shared/Tasks"):
        write(record + ".md", "# " + Path(record).name)
    write("README.md", "# " + name + "\n\nSee [reporting lines](Company/Structure.md). Run `python3 tools/company.py check` after registry changes. Review Company/Policies.md. Copy Templates/Project/Basic to Projects/First. Replace TASK-ID, PROJECT-NAME and OWNER-ID. Fill in the brief, set status to Assigned and ask EMP-0001 to follow AGENTS.md.")
    return check(root)


if __name__ == "__main__":
    commands = argparse.ArgumentParser()
    actions = commands.add_subparsers(dest="action", required=True)
    actions.add_parser("check").add_argument("--verify", action="store_true", help="Fail on stale charts without writing")
    setup = actions.add_parser("start")
    setup.add_argument("destination", type=Path)
    setup.add_argument("name")
    args = commands.parse_args()
    count = check(ROOT, args.verify) if args.action == "check" else start(args.destination, args.name)
    print("Validated active employees:", count)
