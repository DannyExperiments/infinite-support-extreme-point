# An infinite-support extreme point in a combinatorial Banach space

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/infinite-support-extreme-point/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649928.svg)](https://doi.org/10.5281/zenodo.24649928)
<!-- /verification-workflow-badges -->

We construct a noncompact hereditary family of finite sets for which the real combinatorial Banach space has an extreme point that is positive in every coordinate. This answers the finite-support question after Problem 4.0.1 in Sebastian Jachimek's dissertation. [Original question, printed p. 65](https://bip.uni.wroc.pl/download/attachment/50013/rozprawa-doktorska-s_jachimek.pdf#page=67)

Each block has three coordinates of weight 2⁻ⁿ. A generating set takes the distinguished coordinate from every earlier block and two coordinates from the current block; its weight is exactly one. In a two-sided perturbation, the three possible pairs give three equations. Once the earlier blocks vanish, these equations force all three perturbations in the current block to vanish.

For example, each generator ending in block 2 has weights 1/2, 1/4 and 1/4. The orange tile in the guide is the distinguished coordinate from block 1. Teal tiles are the current pair. [Explore the block and pair choices offline](figures/explore.html)

![Six active constraints for the first two blocks, cycling through all pairs](figures/guide.gif)

- [Manuscript PDF](paper/main.pdf) and [full text proof](proof/PROOF.md), including the compact comparison.
- [Mathematical audit](audits/MATHEMATICS.md) and [prior-work audit](audits/PRIORITY.md).
- [Partial Lean verification](formalization/README.md) of the fixed-budget and all-block rational rigidity lemmas.
- [Reproduction instructions](REPRODUCIBILITY.md), [citation](CITATION.cff), and [review status](STATUS.md).

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![Three saturated constraints pin one block, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
