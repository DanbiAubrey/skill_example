---
name: release-changelog
description: Use this skill for releases and changelog edits.
---

# Release changelog

Cut a release for the **greeter** library: promote the pending `Unreleased`
notes into a dated, versioned section, bump the version, and leave the repo in a
verifiable state. Use this whenever someone asks to "cut/tag/ship a release",
"bump the version", or "update the changelog for a release".

## Conventions

- **Versioning:** Semantic Versioning `MAJOR.MINOR.PATCH`.
  - patch → bug fixes only (e.g. `0.1.0` → `0.1.1`)
  - minor → new backwards-compatible features (e.g. `0.1.0` → `0.2.0`)
  - major → breaking changes (e.g. `0.1.0` → `1.0.0`)
- **Changelog format:** Keep a Changelog. Section header is exactly
  `## [X.Y.Z] - YYYY-MM-DD` and groups entries under `Added` / `Changed` /
  `Fixed` / `Removed`.
- **Single source of truth:** the `VERSION` file holds the current version.

## Steps

1. Decide the bump level (patch/minor/major) from the nature of the
   `## [Unreleased]` entries. If unclear, ask before proceeding.
2. Read the current version from `VERSION` and compute the next version.
3. In `CHANGELOG.md`:
   - Insert a new `## [<next>] - <today's date, YYYY-MM-DD>` section
     immediately below `## [Unreleased]`.
   - Move every entry currently under `## [Unreleased]` into that new section,
     preserving the `Added`/`Changed`/`Fixed`/`Removed` grouping.
   - Leave `## [Unreleased]` present but empty (no leftover entries).
4. Write the next version into `VERSION` (no leading `v`, single line).
5. Run `python scripts/verify_changelog.py` and confirm it prints `OK`.
6. Report the released version and the entries you moved.

## Guardrails

- Never invent changelog entries — only move what is already under Unreleased.
- Do not modify already-released sections.
- If `## [Unreleased]` is empty, stop and report that there is nothing to release.

## Example

> "Cut a patch release."

For a repo at `0.1.0` with Unreleased `Added`/`Fixed` notes, on 2026-06-18:
create `## [0.1.1] - 2026-06-18` with those notes, empty out `Unreleased`, set
`VERSION` to `0.1.1`, run the verifier, and report `0.1.1`.
