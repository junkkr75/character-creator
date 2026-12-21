# Third-party notices

Original code in this repository is MIT-licensed (see `LICENSE`).
The assets and library below keep their own licenses. CC0 1.0 deed:
https://creativecommons.org/publicdomain/zero/1.0/

Note on Quaternius licensing: some Quaternius packs are CC0 and some are
under the stricter Quaternius Asset License (QAL),
https://quaternius.com/license.html — that page is **not** the CC0 deed.
Only packs verified CC0 are included in this public build; QAL packs
(Fantasy Races, Bestiary) are excluded entirely.

## 3D assets (all CC0 1.0, by Quaternius unless noted)

| Shipped file(s) | Contents | Source pack / model | License evidence |
| --- | --- | --- | --- |
| `assets/CreatorMale.glb`, `assets/CreatorFemale.glb` (heads, hair, beard, brows) | Superhero Male/Female base heads + hairstyles | Universal Base Characters [Standard] — https://quaternius.itch.io/universal-base-characters | `License_Standard.txt` in pack zip: CC0 1.0 |
| `assets/CreatorMale.glb`, `assets/CreatorFemale.glb` (outfit parts), `assets/tex-ranger-{2,3}.jpg`, `assets/tex-peasant-{2,3}.jpg` | Ranger + Peasant modular outfit parts (body/arms/legs/feet/hood/pauldrons) + authored texture variants | Modular Character Outfits — Fantasy [Standard] — https://quaternius.itch.io/modular-character-outfits-fantasy | `License_Standard.txt` in pack zip: CC0 1.0 |
| `assets/CreatorAnims.glb` | 83 animation clips | Universal Animation Library 1+2 [Standard] — https://quaternius.itch.io/universal-animation-library | Pack page: CC0 1.0 |
| `assets/CreatorProps.glb` (sword, axe, pickaxe, knife, torch, shield, bag, pouch, book, scroll, key, mug, chalice, bottle, potions, candle, lantern) | 15 fantasy props | Fantasy Props MegaKit [Standard] — https://opengameart.org/content/fantasy-props-megakit | `License_Standard.txt` in pack zip: CC0 1.0 |
| `assets/CreatorProps.glb` (pistol, revolver, shotgun, assault rifle, carbine, SMG, sniper rifle, bullpup) | 8 low-poly guns | 50+ LowPoly Guns / Ultimate Gun Pack — https://quaternius.itch.io/ | `License.txt` in pack zip: CC0 1.0 |
| `assets/CreatorProps.glb` (backpack) | Backpack | "Backpack" by Quaternius via Poly Pizza — https://poly.pizza/m/2g9Jm7kvIU | Model page: Public Domain (CC0) |
| `assets/CreatorProps.glb` (radio pack) | Radio | "Radio" by Quaternius via Poly Pizza — https://poly.pizza/m/TPqvwkyWdV | Model page: Public Domain (CC0) |
| `assets/CreatorProps.glb` (helmet + visor) | SWAT head mesh | "SWAT" by Quaternius via Poly Pizza — https://poly.pizza/m/Btfn3G5Xv4 | Model page: Public Domain (CC0) |
| `assets/CreatorProps.glb` (cap / beret) | Helmet dome cropped from character | "Character Soldier" by Quaternius via Poly Pizza — https://poly.pizza/m/PpLF4rt4ah | Model page: Public Domain (CC0) |
| `assets/RobotExpressive.glb` | Robot character + clips | RobotExpressive (three.js examples model) | CC0 1.0 |

Merged GLBs are repacked/rebound versions of the above (parts rebound to
one skeleton, grip-origin normalization, texture resizing, Size shape-key
deltas transferred from the outfits pack's own FBX exports). No other
third-party models are included.

## Library

### three.js — `assets/three.min.js`

MIT License. Full notice:

```
The MIT License

Copyright © 2010-2026 three.js authors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```

Source: https://threejs.org/ — https://github.com/mrdoob/three.js
