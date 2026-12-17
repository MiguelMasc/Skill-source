---
name: motion-t3-code
description: "Use when the user requests the T3 Code design language for a video, diagram, comparison, visual explanation, presentation or interface. Transfer its neutral type hierarchy, spacing, restraint and semantic focus to the given subject. Code and editor chrome have no role unless requested by the brief."
---

# T3 Code · Quiet focus

Start with the viewer's question, the actual subject and the one detail that deserves focus. Borrow the product's restraint and spacing. The brief determines the content. A video about beads shows beads. A short about plants shows plants.

## Use the underlying system

- Choose one calm canvas, dark neutral text, a quieter gray, low-contrast separators and a single blue focus. The included values come from the [T3 Code light palette](https://github.com/pingdotgg/t3code/blob/main/packages/shared/src/themePalettes.ts). For a dark treatment use the corresponding semantic roles from the dark palette and check contrast again.
- Use the native system sans or Inter, with regular body copy, medium labels and one semibold question. Use tabular figures for a clock if available. Monospace, if appropriate for the subject, is a local exception. Organize density by grouping related statements tightly and leaving larger gaps between ideas.
- On a phone, begin around 9% in from the left. Put one question and one supporting fact above the main image. Keep a measurement near the action it describes. On a wide canvas, place evidence alongside the subject. Separate by alignment and white space before adding dividers.
- Carry over visual relationships alone. Omit editor tabs, file names, line numbers, diffs, command prompts, snippets, fake buttons and application framing from a general visual. Do not invent a software metaphor. An actual software brief can use genuine relevant interface elements.

## Move the focus

1. Start with a complete, legible scene. Give every candidate the same neutral treatment until there is evidence to select one. The only strong color should tell the viewer where to look.
2. Change as little as possible when the state changes. Use a brisk 200–400 ms handoff. Transform the one region whose scale needs to change and leave the rest steady. Give a complex spatial change more time.
3. Make the new scale explicit. For the bead race, a moving tick follows time. At the finish, widen the narrow interval around the two closest arrivals. Preserve their true times on a common axis. Keep the winning path and the interval in focus blue.
4. Replace the question with an answer in ordinary language. Connect the number to a visible feature. A quiet cue is enough. For a still, choose the moment the evidence and conclusion fit together.

For the robot, show six feet at natural spacing. Let three become quiet as they lift, then bring the supporting triangle into focus. For a food comparison, align portions on the same baseline and emphasize a single changed ingredient. Remove the text and verify someone can still identify the true subject. Check that the result is discernible without hue and no decorative UI is doing the work.

The [product stylesheet](https://github.com/pingdotgg/t3code/blob/main/apps/web/src/index.css) and shared theme supply reference values. The race, type sizes and time magnification are original adaptations.

## Make the next piece

Open [the two frames](assets/race.jpg) for a visual reference. The left shows motion at 3.90 s and the right shows the explanation at 11.70 s. Take the role colors and starting dimensions from [the tokens](references/tokens.json). Scale from the short edge. Change the layout when the subject or aspect ratio changes.

Keep the user's actual data, claim, camera constraints and delivery format. If asked to make the piece, render it and inspect the opening, fastest motion and final hold at phone size with sound muted. Keep meaning readable through position, labels or shape as well as color. If comparing versions, preserve the action clock and sound across them.
