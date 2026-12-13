# Imagery and identity — Office of Environmental Misplacement

## Primary asset

`app/assets/limen-reception.webp` — AI-generated illustration produced for this project's reception concept; optimized to WebP for offline loading. It depicts a fictional facility, not a photograph of an actual location. Maintain exact institutional signage as selectable HTML text even when an image contains text.

## Fidelity request

The approved direction is the **original curved reception desk** with restrained, cooler office/DMV surface textures and a modest rope queue, not a shiny spa or futuristic research lab. Quiet, oppressive bureaucratic familiarity; no people necessary. Aim for unplaceable but mundane rather than overt horror.

## Do not lose these strings

- `LIMEN`
- `DEPARTMENT OF PERCEPTUAL DISCREPANCIES`
- `WE BUILD THE PLACES BETWEEN PLACES.`
- `Reality is not the medium. The discrepancy is.`
- `WELCOME TO LIMEN.`
- `You are here.`
- `We are still determining where that is.`

The image is an artistic banner, not proof that the actual laboratory is a physical building. Do not embed third-party copyrighted art or fonts without rights review. Do not share font files.

## Approved LIMEN mark

`app/assets/limen-impossible-threshold.svg` is the editable canonical mark. The approved reference is `docs/branding/references/LIMEN_APPROVED_BRAND_BOARD_2026-12-13.webp`, with `LIMEN_APPROVED_LOGO_DETAIL.webp` as supporting detail. Keep the right-wall peak, receding diagonal gradient, shaded doorway and floor depth.

Generate the monochrome, utility and shaded two-tone variants from the canonical SVG:

```sh
python3 tools/build_brand_variants.py
python3 tools/build_brand_variants.py --check
```

Use `app/assets/identity.css` for the LIMEN wordmark font, weight and tracking. The font is the system stack used by the Reception navigation. Do not add or substitute a font file.

The vector was visually compared with the approved references. It is not claimed to be a pixel-identical trace. Keep the reception artwork and its selectable signage unchanged.
