#!/usr/bin/env python3
"""
skill_freeze.py - 技能版本快照
用法: python3 skill_freeze.py [输出目录]
"""
import sys, os, json, datetime, subprocess
from pathlib import Path

WORKSPACE = Path.home() / ".openclaw" / "workspace"
SKILLS_DIR = WORKSPACE / "skills"

def gen_snapshot(out_dir=None):
    now = datetime.datetime.now()
    ts = now.strftime("%Y%m%d_%H%M")

    snap = {
        "version": ts,
        "generated": now.isoformat(),
        "skills": [],
        "scripts": [],
        "pip": [],
    }

    # Skills
    if SKILLS_DIR.exists():
        for skill in sorted(SKILLS_DIR.glob("*")):
            if not skill.is_dir():
                continue
            md = skill / "SKILL.md"
            if not md.exists():
                md = skill / "README.md"
            items = list(skill.glob("*.md")) + list(skill.glob("*.py"))
            snap["skills"].append({
                "name": skill.name,
                "md_exists": md.exists(),
                "files": len(items),
                "size_bytes": sum(f.stat().st_size for f in items),
            })

    # Scripts
    for f in sorted((WORKSPACE / "scripts").glob("*.py")):
        snap["scripts"].append({
            "name": f.name,
            "size": f.stat().st_size,
        })

    # pip freeze
    r = subprocess.run(["pip3", "freeze"], capture_output=True, text=True)
    if r.returncode == 0:
        snap["pip"] = r.stdout.strip().splitlines()

    # Save
    out = Path(out_dir or WORKSPACE.parent) / f"skill_snapshot_{ts}.json"
    out.write_text(json.dumps(snap, ensure_ascii=False, indent=2))
    print("快照: %s" % out)
    print("skills: %d  scripts: %d  pip: %d" % (
        len(snap["skills"]), len(snap["scripts"]), len(snap["pip"])))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else None
    gen_snapshot(out)
