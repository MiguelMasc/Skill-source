# Skill Source

A personal collection of agent skills for reading research papers. Start with a question you can't answer yet.

> I can follow the pooling equation. If I raise the temperature, will the output go up?

Try `$build-intuition` with that equation. It should show you two cases where the same temperature change moves the output in opposite directions. [See the example](examples/temperature.md).

## Get started

Use Python 3.9+ and Git on a system that supports symbolic links. The checkout stays on disk. Each installed skill links back to its source, so edits take effect without copying files.

```sh
git clone https://github.com/MiguelMasc/Skill-source.git
cd Skill-source
python3 scripts/skills.py install
```

This links the research collection into `~/.agents/skills`. Open a fresh Codex session, attach a paper or paste a passage, and try one of these prompts.

```text
$read-paper I have 15 minutes. Which result should I check first?
$derive Where did the normalization term go between equations 4 and 5?
$reinvent Give me the problem the authors faced. Let me try first.
```

## Choose a skill

| When you're thinking… | Use |
| --- | --- |
| Where do I start? | [read-paper](skills/read-paper/SKILL.md) |
| What does this sentence actually say? | [unpack](skills/unpack/SKILL.md) |
| How did they get from here to there? | [derive](skills/derive/SKILL.md) |
| Can we run this on three data points? | [paper-example](skills/paper-example/SKILL.md) |
| What will change if I turn this knob? | [build-intuition](skills/build-intuition/SKILL.md) |
| Why did they choose this design? | [why-this](skills/why-this/SKILL.md) |
| Could I have discovered this myself? | [reinvent](skills/reinvent/SKILL.md) |
| Could I explain it tomorrow? | [check-understanding](skills/check-understanding/SKILL.md) |
| Which result supports the headline? | [claim-evidence](skills/claim-evidence/SKILL.md) |
| What has to be true for this to follow? | [assumptions](skills/assumptions/SKILL.md) |
| Can I find a counterexample? | [break-it](skills/break-it/SKILL.md) |
| Is this the same idea in different notation? | [connect](skills/connect/SKILL.md) |
| Do these results disagree? | [compare-papers](skills/compare-papers/SKILL.md) |
| Where did this idea come from? | [idea-lineage](skills/idea-lineage/SKILL.md) |

## Manage the collection

```sh
python3 scripts/skills.py list
python3 scripts/skills.py install derive unpack --target ~/.claude/skills
python3 scripts/skills.py remove derive unpack --target ~/.claude/skills
git pull --ff-only
python3 scripts/skills.py install
```

Use the same target for installation and removal. A name conflict stops installation before linking. Removal skips files and links owned by other checkouts. Run `python3 scripts/skills.py remove` before moving the checkout to remove the default set of links.

### Optional third-party skills

[The manifest](external/sources.json) pins selected skills from [pstack](https://github.com/backnotprop/pstack) and [Matt Pocock](https://github.com/mattpocock/skills). Review their instructions and licenses before opting in. Third-party code stays in an ignored local checkout. Some skills expect additional tools or project configuration.

```sh
python3 scripts/skills.py install in-your-own-words tdd grill-me
python3 scripts/skills.py remove in-your-own-words tdd grill-me
```

For a version change, remove the old links **before** changing a revision, review the upstream diff, then install the named skills again. Keep the full commit ID in the manifest for reproducibility.

## Development

Run `python3 -m unittest discover -s tests -v` for offline packaging and installer checks. Use the [reading trials](tests/trials.md) to evaluate teaching quality. See the [project roadmap](ROADMAP.md) for current priorities.
