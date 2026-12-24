"""Offline structural verification; never installs packages or calls upstream."""
import json
import re
from pathlib import Path

EXPECTED = {
    "motiondivision/motion": "motion",
    "mrdoob/three.js": "three",
    "pmndrs/react-three-fiber": "@react-three/fiber",
    "pmndrs/drei": "@react-three/drei",
    "pmndrs/react-spring": "@react-spring/web",
    "airbnb/lottie-web": "lottie-web",
    "xyflow/xyflow": "@xyflow/react",
    "apache/echarts": "echarts",
    "ueberdosis/tiptap": "@tiptap/react",
    "lucaong/minisearch": "minisearch",
    "dexie/dexie.js": "dexie",
    "microsoft/playwright": "@playwright/test",
    "vitest-dev/vitest": "vitest",
    "dequelabs/axe-core": "@axe-core/playwright",
    "storybookjs/storybook": "@storybook/react-vite",
}
SHA = re.compile(r"^[0-9a-f]{40}$")


def technical_tools(root: Path) -> list[str]:
    problems = []
    try:
        catalog = json.loads((root / "registries/technical-tools.json").read_text("utf-8"))
        repos = json.loads((root / "registries/repositories.json").read_text("utf-8"))
        tasks = set(re.findall(r"\*\*(\d\d\.\d\d)\*\*", (root / "docs/MASTER_BUILD_PLAN.md").read_text("utf-8")))
        entries = catalog["entries"]
        if catalog["count"] != len(entries) or len(entries) != len(EXPECTED):
            problems.append("technical-tools: invalid count")
        names = [e["name"].casefold() for e in repos["entries"]]
        urls = [e["url"].rstrip("/").removesuffix(".git").casefold() for e in repos["entries"]]
        if len(set(names)) != len(names) or len(set(urls)) != len(urls):
            problems.append("repositories: duplicate normalized name or URL")
        index = dict(zip(names, repos["entries"]))
        seen = {}
        packages = set()
        for e in entries:
            key = e["repository"].casefold()
            pkg = e["package"]
            label = f"technical-tools/{e['name']}"
            if key in seen or pkg.casefold() in packages:
                problems.append(f"{label}: duplicate repository or package")
            seen[key] = pkg
            packages.add(pkg.casefold())
            r = index.get(key, {})
            if (r.get("technical_catalog") != "registries/technical-tools.json"
                    or r.get("technical_catalog_package") != pkg
                    or e["url"].casefold() != f"https://github.com/{key}"
                    or r.get("url", "").casefold() != e["url"].casefold()):
                problems.append(f"{label}: missing or inconsistent repository reference")
            if e["install"] is not False or r.get("install") is not False:
                problems.append(f"{label}: installation not authorized")
            evidence = e["license_evidence"]
            if (e["license"] not in {"MIT", "Apache-2.0", "MPL-2.0"}
                    or not SHA.fullmatch(evidence["blob_sha"])
                    or not evidence["url"].casefold().startswith(f"https://github.com/{key}/blob/")):
                problems.append(f"{label}: invalid licence evidence")
            if not e["compatibility_gate"] or "runtime not tested" not in e["validation_state"]:
                problems.append(f"{label}: missing compatibility gate or runtime limitation")
            if not e["tasks"] or not set(e["tasks"]) <= tasks:
                problems.append(f"{label}: unknown or missing task")
            for field, directory, suffix in [
                ("skills", "skills", "/SKILL.md"),
                ("agents", "agents/engineering", ".md"),
            ]:
                if not e[field] or any(not re.fullmatch(r"[a-z0-9-]+", n)
                    or not (root / directory / (n + suffix)).is_file() for n in e[field]):
                    problems.append(f"{label}: unknown or missing {field}")
        if seen != EXPECTED:
            problems.append("technical-tools: requested repository/package set mismatch")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        problems.append(f"technical-tools: malformed input: {exc}")
    return problems
