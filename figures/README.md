# Worked guide

[Open the interactive guide](explore.html) locally in a browser. Choose a block and a pair to see the finite generator, its exact sum, and the corresponding block equations. The standalone page has no runtime dependencies or external resources.

[The GIF](guide.gif) enumerates all six active constraints in the first two blocks. To redraw it with Pillow and Arial installed:

    python3 make_guide.py --font '/path/to/Arial.ttf' --bold '/path/to/Arial Bold.ttf'

The GIF was drawn with Pillow 13.0.0. Font and Pillow versions may change the encoded bytes.

## Rotating coordinate model

The model illustrates Q3450; see the repo proof for the argument. This is the first block's three active constraint equations. The same incidence matrix governs perturbations in each block.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
