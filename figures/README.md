# Worked guide

[Open the interactive guide](explore.html) locally in a browser. Choose a block and a pair to see the finite generator, its exact sum, and the corresponding block equations. The standalone page has no runtime dependencies or external resources.

[The GIF](guide.gif) enumerates all six active constraints in the first two blocks. To redraw it with Pillow and Arial installed:

    python3 make_guide.py --font '/path/to/Arial.ttf' --bold '/path/to/Arial Bold.ttf'

The GIF was drawn with Pillow 13.0.0. Font and Pillow versions may change the encoded bytes.
