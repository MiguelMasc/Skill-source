# Project roadmap

The first release covers a single reading session, from locating a claim through testing it against another paper. Relevance filtering is out of scope for now.

## Current milestone · Build Intuition

A successful explanation lets the reader predict a new result and explain why. Start with [the temperature example](examples/temperature.md).

- [x] Draft a teaching sequence with one controlled change, a mechanism, a boundary and a transfer question.
- [x] Include cases for geometry, probability and changing sample composition.
- [ ] Run the same prompt with and without the skill on three unfamiliar passages. Save anonymized scores with the rubric in [reading trials](tests/trials.md).
- [ ] Compare a learner's first prediction with their answer to a fresh question after the explanation. Record which misconception survived.
- [ ] Revise the skill when a repeated failure appears. Keep the failing prompt as a regression case.

## Next · Evidence and synthesis

- [ ] Test an ablation with two simultaneous changes and a result reported only in an appendix. Require accurate source locations and calibrated claims.
- [ ] Compare two studies with different denominators. Verify that the agent declines an unsupported ranking.
- [ ] Trace a method across preprints and later publications. Separate documented influence from technical resemblance.

## Later · Personal collections

Add engineering, writing and visualization skills when there is a repeated use case, a self-contained example and a clear right to publish. Keep personal notes and third-party checkouts outside version control.
