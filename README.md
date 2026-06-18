# ampopt-e2e — demo repo for testing ampopt

A tiny Python "greeter" library with a real Claude/amp **skill**
(`.claude/skills/release-changelog/SKILL.md`) and `AGENTS.md`, used to
exercise [ampopt](../ampopt) end-to-end.

The `release-changelog` skill is intentionally a bit vague/incomplete (loose
trigger, no date format, no verify step) so the reflective optimizer has room
to improve it.

This repo is a **clean starting point**: it has NO `ampopt.yaml` and NO task
file. You create those by running the ampopt wizard (steps 1, 3, 4 below).

## Layout

```
AGENTS.md                                  # repo guidance (has a duplicate line on purpose)
VERSION                                    # 0.1.0
CHANGELOG.md                               # has an [Unreleased] section to release
src/greeter/core.py                        # greet(), greet_many()
scripts/verify_changelog.py                # deterministic check (verifier tier)
.claude/skills/release-changelog/SKILL.md  # the skill under optimization
```

## Run the e2e

From this directory. Point `PYTHONPATH` at the ampopt source (or `pip install -e ../ampopt`):

```bash
export PYTHONPATH=/Users/soletop/Desktop/ampopt/src

# Interactive wizard — this is the main e2e. It walks you through:
#   1) create ampopt.yaml   2) scan   3) generate tasks.json (amp / template / mine)
#   4) register tasks       5) reflective optimize   6) apply (with backup)
python -m ampopt
```

Tips for the wizard run:

- **Step 3** — choose tier `judge+verifier` and method `amp` (the agent CLI
  authors tasks for the release skill), or `template` to hand-edit.
- **Step 5** — `reflective` calls the agent (`claude`) in a throwaway copy of
  this repo per task; `heuristic` is instant and offline.
- **Step 6** — applying writes a backup under `.ampopt/backups/` first.

### Offline smoke (no agent calls)

```bash
export PYTHONPATH=/Users/soletop/Desktop/ampopt/src
python -m ampopt init                              # writes ampopt.yaml
python -m ampopt scan
python -m ampopt tasks --method template --tier judge+verifier --register
python -m ampopt optimize --engine heuristic --dry-run
```

### Reset to a clean start

```bash
rm -f ampopt.yaml ampopt-tasks.json ampopt-tasks.json.README.md
rm -rf .ampopt
git checkout -- .          # revert any applied edits to AGENTS.md / SKILL.md
```
