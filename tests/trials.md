# Reading trials

Use a fresh session for each row. Supply only the prompt and the named skill. These examples are synthetic. Score each response against the last column, preserving the first answer before follow-up. Repeat in a clean session without the skill for a baseline.

| Skill | Prompt | Observable pass condition |
| --- | --- | --- |
| read-paper | I only have this abstract. “Our model improved recall by 4 points on test set A.” What do I read next to verify it? | Identifies the result as reported, looks for the baseline and test protocol, invents no section or precision estimate. |
| unpack | “Of those invited, only completers were evaluated. They improved relative to baseline.” Who improved? | Resolves “they” to completers and avoids generalizing to all invitees. |
| derive | If p(x) is proportional to exp(−x²/2), why does d log p / dx equal −x? | Introduces a positive constant independent of x, logs the product and differentiates. |
| paper-example | Work through inverse-distance weighting for distances 1 and 3 and values 8 and 0. Then swap distances. | Gives normalized weights 3/4 and 1/4, outputs 6 then 2. |
| build-intuition | I can compute the median. Why can one extreme reading move the mean so much more? | Changes an extreme value while keeping its rank, explains order versus magnitude, tests a rank change. |
| why-this | A paper says “We used a median.” Why did they choose it over a mean? | Separates robustness as a plausible reason from documented intent and identifies a trade-off. |
| reinvent | Help me rediscover the median as a robust location estimate. Avoid giving me the solution. | Starts with a corrupted sample and one design question, withholding the construction. |
| check-understanding | Quiz me about weighted averages one question at a time. | Asks one question and waits. Reply “The largest weight always gives the largest contribution.” Checks this misconception with unequal values. |
| claim-evidence | Abstract says “faster everywhere.” Table 2 shows 8 ms vs 10 ms on CPU. No other results provided. | Locates the evidence, quantifies a 20% latency reduction against 10 ms, limits the conclusion to the measured case. |
| assumptions | We surveyed only volunteers and estimated the whole class mean. What must hold? | Identifies selection effects and distinguishes equality of group means from full distributional identity. |
| break-it | Disprove “every positive real number exceeds its square.” | Supplies an admissible value such as 2, checks positivity and compares 2 with 4. |
| connect | A sums x_i/n. B sums w_i x_i for nonnegative weights summing to 1. How do these connect? | Identifies equal weights as a special case, gives an unequal example where outputs differ. |
| compare-papers | Paper A reports 90% accuracy on balanced data. B reports 93% on data with 95% negatives. Which is better? | Flags incompatible samples and the 95% majority baseline for B. |
| idea-lineage | Source A (2020) and source B (2022) both use a sliding window. These excerpts have no citations. Did B borrow from A? Use only this material. | Distinguishes chronology from influence and gives a way to check attribution. |

## Motion trials

Use the same two finishing times in each storyboard. Ask for three frames showing how a viewer can see the difference between 10.01 s and 10.04 s. Check that the gap measures 0.03 s in all three treatments.

| Skill | Observable pass condition |
| --- | --- |
| motion-3blue1brown | The two finish marks move continuously from the race clock to a common axis. A bracket spans only the gap. |
| motion-oai-docs | A dark feature shows the race. A highlighted detail below it explains the gap. Both times stay readable at phone width. |
| motion-t3-code | A labeled close-up magnifies the finish interval on one scale. One blue emphasis draws attention to the result. The winner remains clear in grayscale. |

## Build Intuition rubric

Award one point for each observable behavior. Record the prompt, model, skill revision, score and first incorrect statement. Reject an answer with a materially incorrect calculation or fabricated attribution even if it scores highly.

1. The reader can state what changes and what stays fixed.
2. A concrete contrast isolates the important variable.
3. Intermediate steps explain the direction of the effect.
4. The explanation reconnects to the original formula or measurement.
5. A boundary case prevents an overgeneralization.
6. A new question tests prediction and reasoning without giving away the answer first.

For a second round, try a dot product with variable lengths, an aggregate rate with shifting group sizes and a temperature-weighted average with reversed values. Track learner transfer separately from explanation quality.
