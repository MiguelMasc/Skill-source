# Choosing an explanation

These are invented teaching situations. Use the pattern relevant to the reader.

## A quantity depends on a difference

A reader thinks larger scores always sharpen a two-way softmax. Start with equal scores of 0 and 0. Each gets half. Add 100 to both. They still tie because both exponential weights pick up the same factor. Now increase only the second score by ln 3. Its weight triples relative to the first, so it gets 3/4.

Connect this to the formula by dividing both weights by the first. The second probability becomes 1 / (1 + exp(first − second)). A common shift disappears. Scaling both scores by a positive number above one increases a nonzero gap, but leaves a tie intact.

Transfer question — What happens to the leader if we double both scores when both are negative and unequal? The gap doubles, so the leader gains share even though both raw scores fall.

## A visual analogy has a boundary

Show a unit arrow pointing east and a candidate pointing north. The dot product reads the candidate's eastward component. Rotate the candidate toward east while keeping its length fixed. Its projection grows. Then hold direction fixed and double its length. A positive projection doubles too. Direction alone predicts the ranking only under suitable length constraints.

Transfer question — Can a less aligned candidate outscore a perfectly aligned unit candidate? Try (2, 2) against (1, 0) with the same eastward unit query.

## The composition of a sample changes

A method succeeds on 9 of 10 easy cases and 3 of 10 hard ones. In a balanced set it scores 60%. In a set with 90 easy and 10 hard cases at unchanged group rates, it scores 84%. Draw two stacked strips with the same within-group shading and different widths. Width represents prevalence, shading represents within-group performance.

Transfer question — Could overall performance rise even if performance fell in both groups? At 80% and 20% with the new mix, the total is 74%. Check the case mix before proposing a mechanism for improvement.
