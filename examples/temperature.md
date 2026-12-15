# Does a higher temperature mean a larger output?

A worked reading session using an invented excerpt.

> We pool two scalar values using weights proportional to exp(score / T), with T positive. The pooled output is the sum of each value times its normalized weight.

## Build intuition

**Reader** — I understand the formula. Does turning up T turn up the output?

**Tutor** — It makes the two weights more equal. To find out which way the output moves, we need to know which value has the higher score.

Take scores ln 9 and 0. At T = 1 the unnormalized weights are 9 and 1. At T = 2 they become 3 and 1 because dividing a logarithm by two takes the square root after exponentiation.

| Values in score order | T = 1, weights 90% and 10% | T = 2, weights 75% and 25% |
| --- | ---: | ---: |
| 10, 0 | 9 | 7.5 |
| 0, 10 | 1 | 2.5 |

The higher-scoring item loses influence in both rows. In the first row it carried the larger value. In the second row it carried the smaller one.

The ratio of the weights is exp((first score − second score) / T). As T grows, the exponent approaches zero, the ratio approaches one, and both outputs approach 5.

## Check understanding

If the scores tie, what happens when T changes, even when the values differ?

<details>
<summary>Check your prediction</summary>

The score difference is zero for every positive T. Both items keep half the weight, so the output stays at their mean.

</details>

## Break it

The phrase “temperature always changes the output” fails even with unequal scores. Give both items value 7. Every weighted average with normalized positive weights still returns 7.
