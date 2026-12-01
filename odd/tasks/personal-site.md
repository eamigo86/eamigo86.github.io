# Feature: personal-site

Locator: `odd/tasks/personal-site.md` · Engram mirror topic: `odd/personal-site/tasks`

## Objective

Publish a personal site for Ernesto Pérez Amigo at `https://eamigo86.github.io/`, built from the
static generator of `toniferr/toniferr.github.io` (Apache-2.0) and deployed to GitHub Pages by
GitHub Actions.

## Problem and why

The upstream repo is one person's portfolio: their identity is in the content files and also
hardcoded in the generator, it ships three languages (es, en, gl) and it has no tests. The site
must carry only the new owner's data, in English (default) and Spanish, and must be safe to
publish from CI.

## Scope

- New repository with fresh history. Upstream personal content (texts, photo, career, GitHub
  snapshot, favicon initials) is never committed.
- Generator adapted to two languages and to read identity from `content/profile.json`.
- Content written from data the owner confirmed in chat on 2026-11-30.
- Deploy workflow reused, with the test suite run before the build.

Out of scope: redesign of the upstream visual style, custom domain, analytics, comments or forms.

## Constraints

- Python standard library only. No new dependencies, no package manager.
- Apache-2.0: keep `LICENSE`, add `NOTICE`, mark modified upstream files.
- Never publish a company name next to the headline role.
- The contact email is stored split (`user` / `domain`) in `content/profile.json` only. Do not
  write it in plain form anywhere else in the repo.
- Every drafted text that the owner has not seen is listed under "Pending owner review".
- Creating the GitHub repository, enabling Pages and pushing require explicit owner confirmation.

## Engineering settings

- TDD: enabled (source: owner's global agent configuration, strict mode). Observe RED before
  implementation, then GREEN, then refactor.
- Test runner: `python3 -m unittest discover -s tests -v` (defined by this feature; upstream has
  no tests).
- Receipt-driven review: off (decided by the owner's global setting, read on 2026-11-30). No
  review lifecycle is started.
- Delivery: single delivery. The remote does not exist yet, so no pull request is possible before
  the first publication. Work lands as work-unit commits on `feat/personal-site`; merging to
  `main` and pushing is the owner's decision (T7). Forecast is above 400 authored lines (content
  files); accepted because this is a repository bootstrap.

## Confirmed content (owner-approved)

Profile
- Name: Ernesto Pérez Amigo. Headline: Senior Backend Developer (no company).
- Location: Miami, Florida, USA. Career start: 2010.
- GitHub: `eamigo86`. LinkedIn: `https://www.linkedin.com/in/eamigo86/`.
- Site URL: `https://eamigo86.github.io/`. Source repo: `eamigo86/eamigo86.github.io`.
- Languages: `en` (default, site root) and `es` (`/es/`).
- Photo: placeholder supplied by the owner (512x512), stored as `src/img/avatar.jpg`.

Career (newest first). Overlapping dates are intentional.

| # | Role | Organisation | Period | Place | Tags |
|---|------|--------------|--------|-------|------|
| 1 | Senior Backend Developer | International Security Networks | 2024 – present | West Palm Beach, Florida (hybrid) | Python, Django, REST, GraphQL |
| 2 | Senior Backend Developer | Cathedral Software | 2022 – 2024 | Remote | Python, Django, REST |
| 3 | Backend Python/Django Developer | Mr. Milú | 2019 – 2022 | Madrid, Spain | Python, Django, REST |
| 4 | Backend Developer | Wegow | 2018 – 2019 | Madrid, Spain | Python, Django, REST |
| 5 | Senior Backend Developer | International Security Networks | 2017 – 2018 | Remote (Móstoles, Madrid) | Python, Django, REST, GraphQL |
| 6 | Software Developer and Lecturer | Universidad de Guantánamo | 2015 – 2018 | Guantánamo, Cuba | Django, Bootstrap |
| 7 | IT Specialist | UEB de Investigación y Proyectos Hidráulicos Guantánamo | 2010 – 2015 | Guantánamo, Cuba | Django, Bootstrap |

Career texts (es is the owner's wording; en was shown to the owner)

1. Points:
   - es: Diseño y mantengo las APIs REST/GraphQL de la plataforma ISN Suite con Python y Django.
     en: I design and maintain the REST/GraphQL APIs of the ISN Suite platform with Python and Django.
   - es: Migré features del monolito a microservicios (generación de reportes, búsqueda global, importación de datos), reduciendo el tiempo de respuesta en más del 70%.
     en: Migrated monolith features to microservices (report generation, global search, data import), cutting response times by more than 70%.
   - es: Implementé el pipeline de CI/CD con GitLab para automatizar despliegues y pruebas.
     en: Set up the GitLab CI/CD pipeline to automate testing and deployments.
2. Points:
   - es: Cliente: firma global de consultoría estratégica (confidencial).
     en: Client: a global strategy consulting firm (confidential).
   - es: Desarrollo y mantenimiento de sistemas backend críticos, con foco en fiabilidad, seguridad y escalabilidad.
     en: Built and maintained critical backend systems, with a focus on reliability, security and scalability.
3. Points:
   - es: Desarrollé y mantuve el sistema Leonardo247 (Django), siendo uno de los desarrolladores con mayor experiencia del equipo.
     en: Built and maintained the Leonardo247 system (Django) as one of the most experienced developers on the team.
   - es: Colaboré en el diseño de la arquitectura, la lógica de negocio y la evolución del sistema en producción.
     en: Contributed to the architecture design, business logic and evolution of the system in production.
4. Summary:
   - es: Desarrollo backend en Django (Python): APIs, modelos de datos, lógica de negocio y mantenimiento de servicios en producción.
     en: Backend development in Django (Python): APIs, data models, business logic and maintenance of production services.
7. Summary:
   - es: Desarrollé sistemas informáticos a medida para automatizar procesos clave de la empresa, mejorando la eficiencia operativa.
     en: Built custom software to automate the company's key processes, improving operational efficiency.

Education
- Ingeniero en Ciencias Informáticas, Universidad de las Ciencias Informáticas, 2006 – 2011.

Stack (order is significant)
- Languages: Python, Rust, JavaScript, TypeScript
- Backend and APIs: Django, FastAPI, Litestar, GraphQL, Pydantic, Graphene, Django Channels / WebSockets, PyO3, REST, SOAP / XML
- Data: PostgreSQL, MySQL, MongoDB, SQLite, Supabase
- AI: LLMs, RAG, Agents, MCP, Claude
- Cloud and DevOps: Docker, Google Cloud, GitHub Actions, Prometheus · Grafana
- Frontend and mobile: HTML, CSS, TailwindCSS, HTMX, Alpine.js, Datastar, React Native / Expo, Hyperview (server-driven UI)
- Tools: Git, GitHub, GitLab, Jira
- Practices (cross-cutting column): Clean/Hexagonal architecture, Testing/TDD, API design
  (REST / GraphQL), Microservices, CI/CD, Performance optimization, Open-source maintenance,
  Technical documentation (the last six approved by the owner on 2026-11-30)

Projects (owner may change the selection later)
- Featured, in this order (owner decision, 2026-11-30): `django-graphex` (related:
  `graphql-core-speedups`), `dj-hyperview` (reference app: `HyperTodo`),
  `graphene-django-extras`, `graphene-django-subscriptions`. The two 2017 packages stay in
  the list as predecessors.
- Cards: `invoicehub`, `remitmatch`, `cube-solver-rust`.

## Pending owner review

Drafted by the agent, not yet approved. Nothing here may be published before the owner sees it.

- Initials and short name used by the brand mark, favicon and sheet references.
- Hero kicker, greeting and lead; "About" paragraphs; page title and meta description.
- Career texts for entries 5 and 6 (reworded from LinkedIn) and the English degree name.
- Four `oss` career entries (dj-hyperview, django-graphex 2026, current; graphene-django-subscriptions,
  graphene-django-extras 2017): one-sentence summaries and tags, in `content/career.json`.
- UI strings of both languages (nav, section titles and intros, contact text, footer, titleblock
  "Personal site"), in `content/i18n/*.json`.
- Favicon: "E" monogram only (three letters were not legible at 16 px); provisional.
- Hero diagram: first version (clients, api-gateway, services, repos, event-log, agents, api.github,
  inbox) in `content/hero.json`.
- Project files, English drafted from each project's README and Spanish translated by the agent:
  taglines, summaries, highlights, stack chips, links and diagrams of the four featured projects;
  taglines and summaries of `invoicehub`, `remitmatch`, `cube-solver-rust`. The two 2017 packages are
  described as deprecated and succeeded by django-graphex, as their READMEs state.
- Spanish translations of the confirmed career texts that were not in the owner's wording
  (entries 5 and 6, degree name) and of the entry places ("Madrid, España", "Remoto", "híbrido").
- Role titles kept in English in both languages for entries 1 to 5; Spanish role names of
  entry 6 ("Desarrollador de software y profesor") and entry 7 ("Especialista en TI").
- Entry 6 wording, taken from the owner's LinkedIn: "Infotechnology group", "Doctoral Training
  School", "Faculty of Computer Engineering".
- Spanish stack labels and items in `content/skills.json` ("Lenguajes", "Backend y APIs", "Datos",
  "IA", "Cloud y DevOps", "Frontend y móvil", "Herramientas", "Prácticas", "Agentes",
  "Arquitectura Clean/Hexagonal", "Hyperview (UI dirigida por el servidor)").
- Spanish location "Miami, Florida, EE. UU."; JSON-LD address (Florida / US) and `alumniOf`.
- About sentence "most of them building web services with Python, Django and GraphQL".

## Open decisions before publication (owner)

- Commit metadata: every local commit carries the owner's git author email. A push publishes it,
  although the site itself only shows the address obfuscated. Options: accept it, or switch to a
  GitHub noreply address and rewrite the local commits before the first push.
- Font licences: `src/fonts` ships Inter, Space Grotesk and JetBrains Mono as imported from
  upstream, with no licence text. They are believed to be SIL OFL 1.1 (not verified against these
  files), which asks for the licence to travel with the fonts. Fetching the licence files from the
  font projects needs the owner's permission.
- Scheduled workflow: GitHub disables schedules in repositories with no activity for 60 days.

## Tasks

- [x] T1 Bootstrap repository: `LICENSE`, `NOTICE`, `.gitignore`, `.gitattributes`, `README.md`,
      this document. Route: inline (mechanical files, no design decision).
- [x] T2 Import upstream generator verbatim: `build.py`, `src/template.html`, `src/css`, `src/js`,
      `src/fonts`, `.github/workflows/deploy.yml`. Excluded: `content/`, `data/`, avatar, favicon,
      README. Route: inline (mechanical copy).
- [x] T3 Adapt generator and load confirmed content: languages `en`/`es` with `en` at the root,
      identity read from `profile.json`, test suite, profile, i18n, skills, career, avatar,
      favicon. Route: delegated writer (2+ non-trivial files, reading prepares the write).
- [x] T4 Projects, `oss` career entries and project diagrams (hero diagram and GitHub snapshot were
      already done in T3 and left untouched). Route: delegated writer.
- [x] T5 CI/CD and docs: run tests before the build in the workflow, check pinned action
      versions, final README. Route: inline.
- [x] T6 Local verification: release build, both languages, light and dark theme, mobile width.
- [x] T7 Publication (confirmed by the owner on 2026-11-30): create public repo, set Pages
      source to GitHub Actions, push, check the deployment.
- [x] T8 Deploy from version tags: `release.py` (next `vYYYY.MM.NN` tag), `deploy.yml` triggered by
      tags only (weekly and manual runs republish the latest tag), new `ci.yml` for pushes to
      `main` and pull requests, guard tests, docs. Route: inline (owner-approved design, one
      writer).

## Acceptance criteria

- `python3 -m unittest discover -s tests -v` passes.
- `python3 build.py --release` succeeds and writes `dist/index.html` (en) and
  `dist/es/index.html`; no `dist/gl/`.
- No upstream identity remains in the repo or in `dist/` (name, handles, initials, region,
  university, URLs).
- Canonical, hreflang, sitemap and Open Graph URLs point to `https://eamigo86.github.io/`.
- The email never appears in plain form in generated HTML source.

## Progress and evidence

- T1 closed: commit `774614c`. T2 closed: commit `88e59b4`.
- T3 closed: commit `9518a65` (generator, content, tests). Route: delegated writer, strict TDD.
  - RED 1: `python3 -m unittest discover -s tests` with no `content/`: setUpClass error
    (FileNotFoundError content). RED 2: with content but the unmodified generator: 8 of 8 tests
    failed (build crashed on missing `content/i18n/gl.json`; `test_no_upstream_identity` listed
    `build.py: Ferreiro`, `TF-DWG`, etc.).
  - GREEN: `python3 -m unittest discover -s tests -v`: 8 tests, OK.
  - `env -u GITHUB_TOKEN python3 build.py --refresh-github`: anonymous fetch for `eamigo86`,
    33 repos, calendar with 4523 contributions, 0 warnings. `data/github.json` committed.
  - `env -u GITHUB_TOKEN python3 build.py --release`: built `dist/index.html` and
    `dist/es/index.html`, 0 warnings, no `dist/gl/`.
  - `git grep -i -E "toniferr|ferreiro|TF-DWG|galicia|vigo"` outside NOTICE, README.md, odd/ and
    tests/: no matches.
  - Generator notes: `{years}` is now supported in the about text (one-line change), so the
    years of experience do not go stale. The upstream-modification notice in `build.py` does not
    name the upstream repo (the identity check forbids it); NOTICE carries the attribution.
    `github.exclude` stays `[]`: the profile repo `eamigo86` has no code bytes and forks are
    skipped by the generator.
- T4 closed: commit `01910a4` (content only). Route: delegated writer. Sources: public READMEs of the
  owner's repos fetched unauthenticated from raw.githubusercontent.com (including
  `graphql-core-speedups`, `invoicehub`, `remitmatch`, `cube-solver-rust`), plus `data/github.json`.
  - `python3 -m unittest discover -s tests -v`: 8 tests, OK.
  - `env -u GITHUB_TOKEN python3 build.py --release`: 2 languages built, 0 warnings.
  - `git grep -i -E "toniferr|ferreiro|TF-DWG|galicia|vigo"` outside NOTICE, README.md, odd/, tests/:
    no matches.
  - Content-only task: no new test was needed, the existing build tests validate the schema.
  - Links used: repo, docs (django-graphex, dj-hyperview), PyPI (both), HyperTodo repo; each is stated
    in the project README or is in `data/github.json`. Not confirmed by a live request.
  - `graphql-core-speedups` is a `related` link of django-graphex.

- T5 closed: commits `ad6e32e` (tests run before the build in the workflow), `d686870` (README),
  `696ec91` and `f4cc82e` (ignore rules). Route: inline.
  - Pinned actions checked with `git ls-remote --tags`: checkout v7.0.1, configure-pages v6.0.0,
    upload-pages-artifact v5.0.0 and deploy-pages v5.0.1 all resolve to the pinned commits.
- Independent verification of T3 (read-only agent, committed tree `72303e7`): no blocker. Risk tier
  from `gentle-ai review assess`: high (process boundary in `build.py`), review mode off, so no review
  lifecycle was started. Findings applied: `e5b8044` (test that the email is never written joined;
  RED observed with a probe file, `AssertionError: Lists differ: ['leak_probe.txt'] != []`, then
  GREEN, 9 tests), `0b9ff1b` (favicon origin note). Findings left to the owner: see "Open decisions
  before publication". Not verified independently: the T4 content commit `01910a4`.
- T6 closed with limits. `python3 build.py --serve` previewed in the app browser: English and
  Spanish pages render, no console errors, no horizontal overflow at 375 px, theme toggle switches
  to dark. `python3 -m unittest discover -s tests`: 9 tests, OK. `python3 build.py --release`:
  0 warnings. Not done: a full visual pass of every section (screenshots were taken while the pane
  was hidden and its reveal animations were paused); the owner reviews the preview.

- Owner round on 2026-11-30 (after the first preview):
  - Hero lead reworded with the owner's wording, both languages: commit `800c865`. Approved text.
  - Font licence texts: the owner decided not to add them for now.
  - External links: all 11 URLs in `content/` answer 200 (GitHub, both docs sites, both PyPI pages,
    LinkedIn). The site root answers 404 until the first publication.
  - "1 star" singular on project cards: commit `d797056`. RED observed
    (`'<strong>1</strong> star</span>' not found`), then GREEN, 10 tests.
  - Independent fact check of the project write-ups and `oss` entries against fresh copies of the
    READMEs and manifests: nothing wrong, unsupported or outdated. Overstated wording fixed in
    commit `0fb4943` ("read-only" for repositories that are not archived, the dj-hyperview schema
    is a corrected one, cache label), plus four Spanish phrases. Left as is: the `executor` label
    of the graphql-core node, and the historical `channels-api` dependency of the 2017 package.
  - Existing public commits of the owner (graphene-django-extras, django-graphex) already use the
    same author email as the local git configuration, so a noreply address would not hide it.

- Featured projects reordered on the owner's decision: django-graphex, dj-hyperview,
  graphene-django-extras, graphene-django-subscriptions. 10 tests pass, release build 0 warnings.

- T7 closed. The owner confirmed publication in chat. `main` fast-forwarded to the feature
  branch; public repository `eamigo86/eamigo86.github.io` created with the owner's `gh` session;
  Pages source set to GitHub Actions; `main` pushed over HTTPS.
  - Workflow run 46554794736 (push): tests, build, artifact upload and deploy all succeeded.
  - Live checks: `/`, `/es/`, `sitemap.xml`, `robots.txt`, `favicon.svg` and the portrait answer
    200, an unknown path answers 404; `lang` and canonical URLs are right on both pages; featured
    order is django-graphex, dj-hyperview, graphene-django-extras, graphene-django-subscriptions;
    no console errors in the browser; the existing project sites under the same domain still
    answer 200.
  - The local history was rewritten once before the first push to drop one private note from this
    document, so the commit ids above are the published ones.
  - The `github-pages` environment only allows deployments from the `main` branch.

- T8 closed on `feat/tag-deploy` (commits listed by `git log main..feat/tag-deploy`). Owner
  approved the design: deploy only from `vYYYY.MM.NN` tags; checks on every push and PR.
  - RED 1: `python3 -m unittest discover -s tests` with `tests/test_release.py` and no
    `release.py`: `ModuleNotFoundError: No module named 'release'` (1 error).
  - RED 2 (guards, after `release.py` existed, before the workflow edits): 17 tests, 1 failure
    (`test_deploy_runs_on_tags_only`, regex not found in the old deploy.yml) and 1 error
    (`test_ci_never_publishes`, `ci.yml` missing).
  - GREEN: `python3 -m unittest discover -s tests -v`: 17 tests, OK.
  - Not verifiable locally: GitHub Actions semantics (tag filter syntax, tags fetched by checkout
    with `fetch-depth: 0`, `github.event_name` on scheduled runs). Verified by the first tag run.

- T8 remote steps, done by the parent on the owner's request (2026-11-30):
  - `github-pages` environment: tag rule `v*` added next to the branch rule `main`.
  - Push of `main` at `42bbacb`: only the CI workflow ran (run 46556555026, success). No deploy
    run started and the number of Pages deployments stayed at 1.
  - Tag `v2026.11.01` created with `release.py` and pushed: deploy run 46556606279 succeeded
    (tests, build, upload, deploy; the "latest release tag" step was skipped, as expected for a
    tag push). Pages deployments: 2, the newest with ref `v2026.11.01`. `/` and `/es/` answer 200.
  - Not exercised yet: the weekly schedule and the manual dispatch path, which check out the
    latest tag.

- Owner requests after publication (2026-11-30), all on `main` and unpublished until the next tag:
  - LinkedIn and GitHub contact links open in a new tab, with a test. Route: inline.
  - Theme follows the system colour scheme and falls back to dark; a manual choice is stored only
    while it differs from the system, and an unpinned page follows live system changes. Route:
    inline (three small, already-designed edits in `src/js/theme.js`, `src/js/main.js` and
    `src/template.html`). RED observed (`'(prefers-color-scheme: light)' not found`), then GREEN,
    19 tests. Checked in the app browser with the colour scheme emulated: system dark gives dark,
    a live switch to light gives light, toggling against the system stores the choice, the stored
    choice survives system changes and reloads, toggling back to the system theme removes it; no
    console errors. Without JavaScript the page is dark, not system-following.

- Revision shown on the page (owner request, 2026-11-30): the title block and the section
  references print the release tag (`--rev`, passed by the deploy workflow from
  `git describe --tags --exact-match`) instead of the build date, which had drifted from the tag
  (page said 2026.12 while the tag was v2026.11.02, because CI builds in UTC). Route: inline.
  RED observed (build exit 2 on the unknown `--rev`; workflow guard failed), then GREEN.
  The tag path is proven only by the next real release.

- Release v2026.11.03, published by the owner: deploy run 46559188585 succeeded and the live pages
  print `Rev. 2026.11.03` and `REV 26.11.03`, which proves the `--rev` tag path in CI.
- `Makefile` (owner request, 2026-11-30): `help` (default), `serve`, `build`, `test`, `check`,
  `refresh`, `pending`, `next-tag`, `publish`, `clean`. `make help` lists every target with its
  description, enforced by a test (RED: no Makefile; then GREEN). `make publish` runs the tests and
  refuses a dirty tree or a `HEAD` that is not the pushed `main`; observed refusing with
  uncommitted changes. Its tag-and-push line was not run by the agent. Route: inline.

## Next step

Owner reviews and publishes with a new tag when ready
(`tag=$(python3 release.py) && git tag "$tag" && git push origin "$tag"`).
