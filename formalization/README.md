# Partial Lean verification

Lean 4.30.0 and its standard library check the scaled natural-number identity for the block budget, the pair-incidence kernel over the rationals, and the corresponding inductive rigidity statement for arbitrarily many blocks. Here Lean block 0 corresponds to mathematical block 1. The completed real normed space, its norm formula, noncompactness, and the link from a midpoint to the constraint equations are established in the manuscript.

From this directory run:

    lake build
    lean -DwarningAsError=true ActiveConstraints.lean

Compare the second command's output with [the axiom receipt](../receipts/lean-axioms.txt).
