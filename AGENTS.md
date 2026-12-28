# Water Harvester: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/water-harvester`. [`CLAUDE.md`](CLAUDE.md) points here.

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend |
| Repo truth | `00_project_system/MASTER_PLAN.md` and `LICENSING.md` |
| Voice | Zero em dashes and zero spaced en dashes everywhere |

## Core rules

1. **No em dashes or spaced en dashes, ever.** Use commas, semicolons, periods, or parentheses.
2. **Never invent a figure, institution, status, or quote.** Cite a verified source or label the number a goal or horizon target.
3. **Keep the three clocks apart.** Clock 1 (operating today), Clock 2 (piloting or standing up), and Clock 3 (5 to 20 year horizon) never blur.
4. **Navy ink floor.** `#001970` is the darkest ink anywhere in `viewer/` and rendered docs. Never use `#000000`, `black`, or `#131A33`.
5. **Required footer lines.** Every public landing surface (`README.md`, `viewer/index.html`, `wiki/Home.md`) ends with `"a Colorado Startups project"` followed by `"A joint effort with Colorado Compute"`.
6. **Cloud-first compute and $0 spend.** Keep heavy CAD, simulation, and Blender jobs off local laptops.

## Project-specific guardrails

- Thermodynamics floor: condensing 1 L of water vapor moves roughly 0.63 kWh (2.26 MJ) of latent heat. Never claim free energy or perpetual yield.
- Keep dry-air drinking-water capture separate from bulk agricultural/municipal zero-waste solar desalination of salty Mancos Shale and Colorado River runoff.
- Credit MIT (Prof. Evelyn Wang lab), UC Berkeley (MOF-303), UT Austin (hygroscopic hydrogels), and USGS Shiklomanov estimates accurately.

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features and improvements** | Org Project Board (`Ideas`, `Next`, `Doing`, `Done`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, errors, quick fixes** | GitHub Issues (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision and showcases** | GitHub Discussions | Announcements, Ideas, Q&A, Show and tell |

## Git and pull requests

- Work on a dedicated branch off `origin/main` and sign off every commit (`git commit -s`, DCO).
- Enable local hooks once per clone: `git config core.hooksPath .githooks`.
- Never push directly to `main`, force-push, use `--no-verify`, or commit secrets.
- Every pull request passes `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO`, plus 1 fresh independent AI review at pinned head SHA before squash merge (`--match-head-commit <sha>`).
