# Feature: linkedin-wording-sync

Locator: `odd/tasks/linkedin-wording-sync.md` · Engram mirror topic: `odd/linkedin-wording-sync/tasks`

## Objective

Bring the site texts in line with the wording the owner approved for LinkedIn on 2026-12-01, only
where the owner confirms it for the site.

## Problem and why

The owner rewrote the About text and several career entries while updating LinkedIn, so the site
now says something different.

## Scope

`content/i18n/es.json`, `content/i18n/en.json` (`about.body`) and `content/career.json`.
Out of scope: layout, generator, publishing.

## Constraints

- Every changed text is shown to the owner (current and proposed, es and en) and approved before
  it is edited.
- Avoid wording that ages quickly (exact percentages, star counts, present-tense job
  descriptions).
- The constraints of `odd/tasks/personal-site.md` still apply.
- No push, merge or tag: publishing is the owner's decision.

## Engineering settings

- TDD: enabled (source: `odd/tasks/personal-site.md`). Runner:
  `python3 -m unittest discover -s tests -v`. Content-only edits add no test; the existing build
  tests validate the content.
- Receipt-driven review: off (`gentle-ai review mode status`, global).
- Delivery: `ask-on-risk`; forecast well under 400 changed lines. Branch
  `feat/linkedin-wording-sync` in a separate worktree, because other sessions share the main
  checkout.
- Route: inline (mechanical text replacements in already-read files).

## Tasks

- [x] S1 About: replace paragraphs 2 and 3 in both languages (approved). Paragraph 1 keeps
      `{years}` and paragraph 4 is already identical.
- [x] S2 Career: International Security Networks, 2024 - present (approved).
- [x] S3 Career: Cathedral Software (approved; adds the city and drops "confidential").
- [x] S4 Career: Mr. Milú (approved).
- [x] S5 Career: International Security Networks, 2017 - 2018 (approved).
- [x] S6 Career: Universidad de Guantánamo (approved).
- [x] S7 Career: UEB (approved).

Wegow already matches.

## Acceptance criteria

- `python3 -m unittest discover -s tests -v` passes.
- `python3 build.py --release` succeeds with no warnings.

## Progress and evidence

- S1: `python3 -m unittest discover -s tests`: 22 tests, OK. `python3 build.py --release`:
  2 languages, 0 warnings; the new paragraph is present in both built pages. Commit `eea1377`.
- S2: 22 tests, OK; release build with 0 warnings; new wording present in the built page.
- S3: 22 tests, OK; release build with 0 warnings; the new place is present in the built page.
- S4: 22 tests, OK; release build with 0 warnings; new wording present in the built page.
- S5: 22 tests, OK; release build with 0 warnings; new wording present in the built page.
- S6: 22 tests, OK; release build with 0 warnings; new wording present in the built page.
- S7: 22 tests, OK; release build with 0 warnings. Every work entry text of both languages is in the
  built pages and the replaced phrases are gone. Not checked visually in a browser.

## Next step

Merged into `main` on the owner's request. Pushing `main` and publishing with a tag remain the
owner's decision.
