# VO2MAX 3000 Concept Sheet

[Open the one-page PDF](../VO2MAX-3000.pdf) · [Read the design](../../designs/2-box.md)

The [product close-up](VO2MAX-3000-product.png) and [indoor cycling scene](VO2MAX-3000-cycling.png) are concept renders of design 2, without a CO₂ sensor. The [image prompts](prompts.md) record the art direction. Any dimensions in the prompts describe the appearance only. The proposed breathing circuit still needs an independent safety review.

## Rebuild the PDF

[build.py](build.py) draws the lettering, callouts, icons, timing diagram, budget and QR code over the two PNGs. It uses the saved images directly. The QR code and links point to the build plan that supplied the figures on the sheet.

Put these six static TrueType files in one directory. The versions below match the original artwork.

| Family | Version | Files |
| --- | --- | --- |
| Inter | 4.001 | `Inter-Regular.ttf`, `Inter-Bold.ttf` |
| Inter Tight | 3.004 | `InterTight-Bold.ttf`, `InterTight-BoldItalic.ttf` |
| Archivo Expanded | 2.001 | `ArchivoExpanded-BoldItalic.ttf` |
| DM Mono | 1.000 | `DMMono-Regular.ttf` |

Run this command from the repository root with [uv](https://github.com/astral-sh/uv). It reads the Python dependencies from the script.

```sh
uv run media/concept-sheet/build.py --font-dir /path/to/fonts --output proof.pdf
```

Omit `--output` to replace the published copy in `media/VO2MAX-3000.pdf`. The default font directory is `~/Library/Fonts`. Check the figures against the linked plan before publishing a revision.
