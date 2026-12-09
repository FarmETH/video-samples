# Tosco-Bot Spine (Spine 4.2)

Produced by Tosco.

## Contents
- `export/` – game-ready files: `tosco-bot.json` (skeleton), `.atlas` + `.png` (packed texture)
- `images/` – individual part images (names match the attachments)
- `preview/` – animation preview and step-by-step rig breakdown video

## Rig
- 15 bones: root → hip → body / head / shoulders → hands; head → eyes / brows; legs; spark
- 15 slots, eye and spark attachment swaps
- Animations, hand-style keys with bezier ease curves:
  - `idle` – 1.0 s seamless loop (breathing, arm follow-through, blink)
  - `hit` – 1.5 s (recoil, squash, spark, overshoot settle)
  - `happy` – 1.5 s (anticipation, hop, arms up, landing squash)

## Open in the Spine editor (to get a .spine project)
1. Spine → menu → **Import Data** → choose `export/tosco-bot.json` → **New project**.
2. The images path points to `../images/`, so the parts load automatically.
3. **Save** → `tosco-bot.spine`.
4. To re-export: **Export** → JSON or Binary, with **Pack atlas** on.

## Use in a game
Any Spine 4.2 runtime: load `tosco-bot.atlas` + `tosco-bot.json`.

## Credits
Character art: SuperBoxBot by SpriteAttack, CC0 (opengameart.org).
