# Character Creator / Sprite Generator

Sims-like character creation tool: design a character in 3D, then export
2D sprites (directions, Pixel/Ink/Palette/Dither/Cartoon/Metal Slug-style
filters, PNG / animation sheet / all-directions sheet).

- Human Male/Female with modular outfit parts (Ranger/Peasant), hair,
  beard/brows, skin/hair colors, outfit tints and texture variants,
  per-part Size sliders, props and guns, 83 animations.
- Robot body with skeleton proportion presets.
- Good/Evil Rock/Paper/Scissors soldier presets.
- Mobile-first: sticky model stage, swipeable tabs
  (Character / Body / Outfit / Props / Animation / Look / Export).

Static site: `index.html` + `assets/` (GLB models, textures,
three.min.js). No build step. Deploy on Vercel (framework Other,
root `./`, no build command).

## Public build & licenses

This is the clean public build. Characters whose packs do not allow
redistribution of the assets themselves are excluded entirely — files,
picker entries and presets — and `tools/check-public.py` fails if any
of their asset filenames reappear. Run it before publishing:

    python3 tools/check-public.py

Original code: MIT (see `LICENSE`). Assets: Quaternius Universal
Base Characters, Modular Character Outfits — Fantasy, Universal
Animation Library, Fantasy Props MegaKit, Ultimate Gun Pack and
Poly Pizza military props, plus RobotExpressive — all CC0 1.0
(https://creativecommons.org/publicdomain/zero/1.0/). Note:
https://quaternius.com/license.html is the stricter Quaternius Asset
License (QAL) that applies to some other packs, not the CC0 deed;
QAL packs are excluded from this build. three.js is MIT. Full
per-asset sources and notices: `THIRD_PARTY_NOTICES.md`.
