# An infinite-support extreme point in a combinatorial Banach space

We construct a noncompact hereditary family of finite sets for which the real combinatorial Banach space has an extreme point that is positive in every coordinate. This answers the finite-support question after Problem 4.0.1 in Sebastian Jachimek's dissertation. [Original question, printed p. 65](https://bip.uni.wroc.pl/download/attachment/50013/rozprawa-doktorska-s_jachimek.pdf#page=67)

Each block has three coordinates of weight 2⁻ⁿ. A generating set takes the distinguished coordinate from every earlier block and two coordinates from the current block; its weight is exactly one. In a two-sided perturbation, the three possible pairs give three equations. Once the earlier blocks vanish, these equations force all three perturbations in the current block to vanish.

For example, each generator ending in block 2 has weights 1/2, 1/4 and 1/4. The orange tile in the guide is the distinguished coordinate from block 1. Teal tiles are the current pair. [Explore the block and pair choices offline](figures/explore.html)

![Six active constraints for the first two blocks, cycling through all pairs](figures/guide.gif)

- [Manuscript PDF](paper/main.pdf) and [full text proof](proof/PROOF.md), including the compact comparison.
- [Mathematical audit](audits/MATHEMATICS.md) and [prior-work audit](audits/PRIORITY.md).
- [Partial Lean verification](formalization/README.md) of the fixed-budget and all-block rational rigidity lemmas.
- [Reproduction instructions](REPRODUCIBILITY.md), [citation](CITATION.cff), and [review status](STATUS.md).
