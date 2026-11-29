# Reproducibility

From the repository root, run the exact rational diagnostic with Python 3:

    python3 -IB verification/check.py

The diagnostic checks every active row and the constraint matrix rank for 24 blocks. Compare against [the receipt](receipts/finite.txt). The general rank and rigidity arguments are in the manuscript and the partial Lean package.

- [Rebuild the Lean portion](formalization/README.md).
- [Typeset the paper](paper/BUILD.md).
- [Open or regenerate the worked guide](figures/README.md).

Use \`sha256sum --check --strict SHA256SUMS.txt\` or \`shasum -a 256 -c SHA256SUMS.txt\` to confirm the packet inventory.
