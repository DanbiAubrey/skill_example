# ampopt-e2e — demo repo for testing ampopt

A tiny Python "greeter" library with a real Claude/amp **skill**
(`.claude/skills/release-changelog/SKILL.md`) and `AGENTS.md`, used to
exercise [ampopt](../ampopt) end-to-end.

The `release-changelog` skill is intentionally a bit vague/incomplete (loose
trigger, no date format, no verify step) so the reflective optimizer has room
to improve it.

## Layout

```
AGENTS.md                                  # repo guidance (has a duplicate line on purpose)
VERSION                                    # 0.1.0
CHANGELOG.md                               # has an [Unreleased] section to release
src/greeter/core.py                        # greet(), greet_many()
scripts/verify_changelog.py                # deterministic check (verifier tier)
.claude/skills/release-changelog/SKILL.md  # the skill under optimization
ampopt-tasks.json                          # judge + verifier tasks (already registered)
ampopt.yaml                                # config (agent_binary: claude)
```

## Run ampopt against it

From this directory. Point `PYTHONPATH` at the ampopt source (or `pip install -e ../ampopt`):

```bash
export PYTHONPATH=/Users/soletop/Desktop/ampopt/src

# 0) quick offline sanity — heuristic engine, no agent calls, preview only
python -m ampopt optimize --engine heuristic --dry-run

# 1) full interactive wizard (TUI)
python -m ampopt

# 2) non-interactive reflective run (calls the agent / claude)
python -m ampopt optimize --kind both --engine reflective
#    add --apply to write changes (a backup is saved under .ampopt/backups/)

# tasks are already in ampopt-tasks.json; to regenerate them with the agent:
python -m ampopt tasks --method amp --tier judge+verifier --force --register
```

The reflective run launches the agent (`claude`) in a throwaway copy of this
repo for each task, scores the candidate `SKILL.md` / `AGENTS.md`, and keeps a
rewrite only if it beats the seed on held-out tasks.
