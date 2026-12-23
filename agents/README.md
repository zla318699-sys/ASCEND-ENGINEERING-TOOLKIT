# Agents

Two groups, kept apart on purpose.

| Group | Where | What they are |
|---|---|---|
| **Engineering** (14) | `agents/engineering/` in this repository | Definitions for Claude Code. They build ASCEND and never ship with it. |
| **Educational** (12) | `apps/api/ascend/agents/` in the app, described in its `docs/agents/educational/` | Running code with typed inputs and outputs. Learners use them. |

## Use the engineering agents

Copy the ones you need into the project you are working on. Nothing is installed or started by itself:

```bash
mkdir -p .claude/agents && cp path/to/toolkit/agents/engineering/qa-engineer.md .claude/agents/
```

Claude Code then offers `ascend-qa-engineer`. The `tools:` line is a limit that Claude Code applies, not a suggestion: the reviewer and the security engineer cannot edit files.

## Who works after whom

```text
orchestrator
  product-architect ─ ui-ux-designer ─ figma-specialist
  software-architect ─ database-engineer ─ backend-engineer
                     └ frontend-engineer ─ animation-engineer ─ three-d-engineer
  qa-engineer ─ security-engineer ─ performance-engineer ─ code-reviewer
```

The author of a change never reviews it. On a computer with 7 GB of memory, run two heavy agents at most.

## Handoff

Every agent ends with this, and starts by reading it:

```yaml
task: T-142
from: backend-engineer
to: frontend-engineer
status: done            # done | blocked | needs-decision
changed: [apps/api/ascend/planner/router.py]
contract: docs/api/openapi.json#/paths/~1api~1v1~1plan
evidence:
  - command: uv run pytest tests/api/test_planner.py
    exit: 0
    says: "14 passed"
open: []                # questions, each with a recommendation
```

`status: done` without a command and what it said is not accepted.

## Check the definitions

```bash
python3 scripts/verify.py
```

It fails when a part is missing, a tool is unknown, or an agent that must not change files is allowed to.

**What this does not prove.** The definitions are complete and Claude Code can load them. The first version of ASCEND was built in one session that followed the same rules by itself; these agents were not started as separate workers.
