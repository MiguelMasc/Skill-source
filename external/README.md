# External catalog

Use `python3 scripts/skills.py list @matt` from the repository root to preview a group. Substitute a skill name to see its declared companions. Review the linked sources and their licenses before installing. Installing creates links. Invoking a skill can involve additional tools, accounts, model usage or project changes.

## pstack · 16

[Inspect the pinned source](https://github.com/backnotprop/pstack/tree/dc4938dcef15a2b1417cc5457a2e3a5b1bdade37/skills) · `@pstack`

- **Understand a codebase** — `how`, `why`, `architect`, `blast-radius`
- **Clarify a problem** — `in-your-own-words`, `sharpen`, `reframe`, `figure-it-out`
- **Check the work** — `benchmark-checklist`, `show-me-your-work`, `correct`, `typescript-best-practices`
- **Explain and edit** — `technical-writing`, `unslop`, `bro`, `ketchup`

This selection keeps the names `teach` and `tdd` available for Matt's implementations.

## Matt Pocock · 27

[Inspect the pinned source](https://github.com/mattpocock/skills/tree/665a2d04a818b88e57e5f535f958794134857c25/skills) · `@matt`

- **Study and communicate** — `teach`, `research`, `wait-what`, `writing-for-agents`, `to-questionnaire`, `handoff`
- **Explore a design** — `grill-me`, `grilling`, `grill-with-docs`, `domain-modeling`, `prototype`, `codebase-design`, `improve-codebase-architecture`
- **Plan delivery** — `ask-matt`, `setup-matt-pocock-skills`, `wayfinder`, `to-spec`, `to-tickets`, `triage`
- **Build and review** — `implement`, `implement-spec`, `tdd`, `diagnosing-bugs`, `code-review`, `pr`, `retro`, `wizard`

The engineering and productivity directories are included. Some workflows expect project-specific issue tracking or can publish tickets. Review `setup-matt-pocock-skills` before using those workflows. It can write project configuration.

## Theo Browne · 10

[Inspect the pinned tstack source](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills) · `@tstack`

- **Review with other models** — `council`, `sol-loop`
- **Collaborate on GitHub** — `file-pr`, `leaving-pr-comments`, `babysit-pr`
- **Resume work** — `catch-up`, `modernize`, `takeover`
- **Finish a change** — `full-stop`, `full-send`

GitHub workflows expect authenticated `gh`. The PR watcher uses Python 3. Multi-model reviews require access to the requested providers. Installing this collection grants no credentials or permissions.

**Review the triggers before enabling these globally.** The upstream `catch-up` procedure includes closing obsolete work. `full-stop` can push and open a PR even when the phrase appears as emphasis. `full-send` can merge. Install individual skills if you only want part of this behavior.

For instance, `python3 scripts/skills.py install file-pr` includes `leaving-pr-comments`. It leaves the merge workflow uninstalled.
