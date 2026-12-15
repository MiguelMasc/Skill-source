# Working on Skills

Keep each skill independently installable under skills/<name> with SKILL.md and agents/openai.yaml. Write the description around the reader's problem. Link supporting files relative to the skill folder.

For teaching changes, add a discriminating case to tests/trials.md. Use invented excerpts or link to authorized public sources. Keep private papers, chat exports, local configuration and external checkouts out of commits.

Run python3 -m unittest discover -s tests -v before committing. Exercise installer changes in a temporary target. Keep external sources opt-in and pin full Git commit IDs. Review the staged file list before publishing.
