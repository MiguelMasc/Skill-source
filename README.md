# Skill Source

A personal collection of agent skills for reading research papers and [explaining ideas visually](#motion-and-diagrams). Start with a question you can't answer yet.

> I can follow the pooling equation. If I raise the temperature, will the output go up?

Try `$build-intuition` with that equation. It should show you two cases where the same temperature change moves the output in opposite directions. [See the example](examples/temperature.md).

## Get started

Use Python 3.9+ and Git on a system that supports symbolic links. The checkout stays on disk. Each installed skill links back to its source, so edits take effect without copying files.

```sh
git clone https://github.com/MiguelMasc/Skill-source.git
cd Skill-source
python3 scripts/skills.py install
```

The default install links 14 research skills and 3 motion skills into `~/.agents/skills`. To use the Codex skills directory instead, run `python3 scripts/skills.py install --target ~/.codex/skills` from the checkout. Open a fresh Codex session, attach a paper or paste a passage, and try one of these prompts.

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

## Motion and diagrams

Pick the visual approach that fits the question. Each skill includes its own reference images, colors, type sizes and timing suggestions.

| Skill | Example prompt |
| --- | --- |
| [motion-3blue1brown](skills/motion-3blue1brown/SKILL.md) | `$motion-3blue1brown Unroll one turn of a wheel to show why it travels 2πr.` |
| [motion-oai-docs](skills/motion-oai-docs/SKILL.md) | `$motion-oai-docs Show what changes in a spectrogram when I double the pitch. Keep the time axis fixed.` |
| [motion-t3-code](skills/motion-t3-code/SKILL.md) | `$motion-t3-code Two runners finish in 10.01 and 10.04 seconds. Magnify the last tenth of a second so I can see the gap.` |

To install just these three in Codex, run `python3 scripts/skills.py install motion-3blue1brown motion-oai-docs motion-t3-code --target ~/.codex/skills`.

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

The [external catalog](external/README.md) includes 43 optional skills. Install them by name or group. The [manifest](external/sources.json) pins each source to a full commit. External code stays in ignored local checkouts.

| Collection | Count | Good starting points |
| --- | ---: | --- |
| [pstack](https://github.com/backnotprop/pstack) · `@pstack` | 16 | `how`, `why`, `benchmark-checklist`, `technical-writing` |
| [Matt Pocock](https://github.com/mattpocock/skills) · `@matt` | 27 | `teach`, `research`, `grill-me`, `diagnosing-bugs` |

Preview a selection with `list`. You can mix names and groups. For example, try these research and writing companions.

```sh
python3 scripts/skills.py list teach research technical-writing benchmark-checklist
python3 scripts/skills.py install teach research technical-writing benchmark-checklist
python3 scripts/skills.py list @matt
```

Review [requirements and side effects](external/README.md) before installing a group. To install or remove a full collection, use its group name, e.g. `python3 scripts/skills.py install @pstack` and `python3 scripts/skills.py remove @pstack`.

Named installs include declared companions automatically. Removing a name leaves shared companions in place. Use `list grill-me` to see both `grill-me` and `grilling`, then `remove grill-me grilling` to remove both if unused.

For a version change, remove the old links **before** changing a revision, review the upstream diff, then install the named skills again. Keep the full commit ID in the manifest for reproducibility.

## Development

Run `python3 -m unittest discover -s tests -v` for offline packaging and installer checks. Use the [reading trials](tests/trials.md) to evaluate teaching quality. See the [project roadmap](ROADMAP.md) for current priorities.
