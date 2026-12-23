# Imagery and identity — Office of Environmental Misplacement

## Primary asset

`app/assets/limen-reception.webp` is the approved Reception artwork. Its immutable Git blob is `32f9864db4070ed01cad648744d171482b2fc89a`. Keep its bytes unchanged. It depicts the fictional facility, not a photograph of an actual location. Keep institutional signage as selectable HTML text.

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

`app/assets/limen-impossible-threshold.svg` is the approved canonical mark. The approved reference is `docs/branding/references/LIMEN_APPROVED_BRAND_BOARD_2026-12-13.webp`, supported by `LIMEN_APPROVED_LOGO_DETAIL.webp`.

Preserve the right-hand wall's visible triangular peak, softly graded receding diagonal, shaded inner portal, distant lit door, and tiered floor. Keep the peak on the wall, not the diagonal beam.

Generate these four color variants from the canonical SVG. Their geometry stays identical:

| Variant | File |
| --- | --- |
| Light monochrome | `app/assets/limen-impossible-threshold--mono-light.svg` |
| Dark monochrome | `app/assets/limen-impossible-threshold--mono-dark.svg` |
| Utility | `app/assets/limen-impossible-threshold--utility.svg` |
| Two-tone shaded | `app/assets/limen-impossible-threshold--two-tone.svg` |

Run `python3 tools/build_brand_variants.py` to regenerate variants and `python3 tools/build_brand_variants.py --check` to check generated files against the canonical SVG.


Use `app/assets/identity.css` for the LIMEN wordmark font, weight and tracking. The font is the system stack used by the Reception navigation. Do not add or substitute a font file.

The four existing 2400×1350 local department WebPs are used as both their page heroes and Reception tiles. Their responsive image crops live in shared `app/assets/scenes.css`. The Visitor Guide uses a separate, generated orientation hall scene in `app/assets/limen-induction.webp` (1942 × 809). The image contains no signage. Its heading and guidance remain selectable HTML.

## Facility navigation

Edit the facility header in `app/index.html` and its scoped styles in `app/assets/identity.css`. Run `python3 tools/sync_navigation.py` after changing the markup. Each page ships with working relative links even when opened locally with scripts disabled. To add a facility page, include the identity stylesheet and an empty `<header class="facility-header"></header>` before running the sync tool. Include the route in the layout test in `tests/test_navigation.py`. The validator checks for drift without writing files.

All active app HTML pages use the canonical SVG favicon at `assets/limen-impossible-threshold.svg` or its relative equivalent.

The vector was visually compared with the approved references. It is not claimed to be a pixel-identical trace. Keep the reception artwork and its selectable signage unchanged.
