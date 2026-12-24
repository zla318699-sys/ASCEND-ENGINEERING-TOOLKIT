#!/usr/bin/env python3
"""Checks the toolkit: registries are readable and honest, and every agent has its eight parts. Reads only."""

import json
import re
import sys
from verify_technical_tools import technical_tools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"DISCOVERED", "AVAILABLE", "INSTALLED", "CONNECTED", "INVOKED", "VERIFIED", "BLOCKED", "NOT APPLICABLE"}
PARTS = [
    "Responsibilities", "Inputs", "Outputs", "Authorized tools", "Model requirements", "Failure handling",
    "Evaluation criteria", "Communication contract",
]
TOOLS = {"Read", "Grep", "Glob", "Bash", "Edit", "Write", "Task", "TodoWrite"}
READ_ONLY = {"security-engineer", "code-reviewer"}
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)")


def agents() -> list[str]:
    problems = []
    files = sorted((ROOT / "agents/engineering").glob("*.md"))
    if len(files) != 14:
        problems.append(f"agents: expected 14, found {len(files)}")
    for file in files:
        text = file.read_text("utf-8")
        match = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not match:
            problems.append(f"{file.name}: no front matter")
            continue
        head = dict(line.split(": ", 1) for line in match[1].splitlines())
        tools = {t.strip() for t in head.get("tools", "").split(",") if t.strip()}
        if head.get("name") != f"ascend-{file.stem}":
            problems.append(f"{file.name}: its name does not match the file")
        if len(head.get("description", "")) < 40:
            problems.append(f"{file.name}: the description does not say when to use it")
        problems += [f"{file.name}: unknown tool {t}" for t in tools if t not in TOOLS and not t.startswith("mcp__")]
        if file.stem in READ_ONLY and tools & {"Edit", "Write"}:
            problems.append(f"{file.name}: must not be able to change files")
        for part in PARTS:
            body = re.search(rf"^## {part}\n(.+?)(?=^## |\Z)", text, re.S | re.M)
            if not body or len(body[1].strip()) < 20:
                problems.append(f"{file.name}: '{part}' is missing or empty")
    return problems


def registries() -> list[str]:
    problems = []
    for name in ("repositories", "skills", "plugins", "mcp-servers"):
        data = json.loads((ROOT / f"registries/{name}.json").read_text("utf-8"))
        if data["count"] != len(data["entries"]):
            problems.append(f"{name}: count says {data['count']}, there are {len(data['entries'])}")
        for entry in data["entries"]:
            audit = entry.get("audit")
            if audit and audit["status"] not in STATUSES:
                problems.append(f"{name}/{entry['name']}: unknown status {audit['status']}")
            if audit and audit["status"] in {"INVOKED", "VERIFIED"} and not audit.get("evidence"):
                problems.append(f"{name}/{entry['name']}: {audit['status']} needs evidence")
    return problems


def secrets() -> list[str]:
    found = []
    for file in ROOT.rglob("*"):
        if file.is_file() and not {".git", "external"} & set(file.relative_to(ROOT).parts) and file.stat().st_size < 1_000_000:
            if SECRET.search(file.read_text("utf-8", errors="ignore")):
                found.append(f"{file.relative_to(ROOT)}: looks like a secret")
    return found


if __name__ == "__main__":
    all_problems = agents() + registries() + technical_tools(ROOT) + secrets()
    print("\n".join(all_problems) or "PASS: 14 agents, five registries, 15 technical tools, no secret. This does not prove that an outside service is connected.")
    sys.exit(bool(all_problems))
