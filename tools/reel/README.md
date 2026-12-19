# reel: free kinetic-typography video maker

Makes 9:16 motivational reels in the Fortune Global style. The video is animated text, particles, light rays and the logo, and the music is synthesized on the spot. It runs entirely on this machine: no paid APIs and no stock assets. Your own photos and clips can go underneath (see Footage).

## Setup (once)
```
cd tools/reel
npm install              # fonts: Anton + Montserrat (OFL)
pip install numpy scipy  # music synthesis
```
It needs `ffmpeg`, plus Playwright's Chromium, which is preinstalled in Claude cloud sessions.

## Make a video
1. Copy `videos/002-start-today/reel.json` to a new folder and edit `scenes` (words, timing, style) and `music` (cues).
2. Preview stills: `node render.js <reel.json> <outdir> --preview 1,5,9.3`
3. Render: `node render.js <reel.json> <out.mp4>`. 24 s takes about 2 minutes.

## Scene styles
`reveal`, `clock`, `glitch`, `flicker`, `dim`, `impact`, `strike` (set `"strike": <line index>`), `rise`, `slam`, `hero`, `complete`, `endcard`.
Interface scenes (see `videos/004-you-2-0/reel.json`): `dialog` (pop-up with an animated cursor and click), `terminal` (uninstall list), `install` (percentage plus skills).
Chat scene (see `videos/005-features-tell-trust-sells/reel.json`): `chat` shows a phone conversation. Each message has `from` (`me`/`them`), `text` or a `list`, an optional `typing` lead-in in seconds and `hit` for the key reply. Add `stamp` and `caption` (wrap a word in `*` to highlight it) for the verdict, and set `accent` to `cold` or `gold`.
Message sounds in `music`: `sends`, `recvs`, `typing`, `kachings`, `womps` and `thumps`.
Workout scene (see `videos/006-every-no-is-a-rep/reel.json`): `workout` shows a barbell that gains a NO plate on each early rep, a rejection quote card and a rep counter. It takes `reps` (times), `quotes`, and `yes` with `quoteAt`, `t`, `quote` and `word` for the final rep. Use `"confetti": [t]` for a gold burst, and `clanks` (`[t, gain, weight, semitones]`) for rep sounds.
Story scenes (see `videos/007-two-doors/reel.json`):
- `doors`: two doors. Door 2 glows. It takes `open`, a push-in `zoom`, and `dim`/`strikeAt` to cross out door 1.
- `loop`: the same day going round faster and faster, with a year counter.
- `path`: a gold path climbing through `steps`.
- Any scene can add an apply `button` with a cursor click.
- Counters take `label` and `suffix` (for example `"SINCE 2010"`, `"+"`).
- Extra sounds: `creaks` and `alarms`.
Landscape and branding (see `videos/008-village-road/reel.json`):
- `"scenery"` draws a night village with a road to the horizon behind the text scenes. Its options:
  - `windowOn`: when the lit window appears
  - `dawn`: horizon glow
  - `travel`: road speed-up
  - `sunrise`: the sun rises and the city skyline grows
  - `lightUp`: city windows switch on
  - `dim`: darkens the scenery
  - `until`: when the scenery ends
- `"ring"` puts words on two counter-rotating circles that shatter at `breakAt`.
- `"watermark": {"text": "FGO", "alpha": 0.22, "size": 64, "vx": 70, "vy": 55}` adds a translucent mark that drifts and bounces round the frame for the whole video. Add it to any reel.json.
- Any text scene can take a `"chip"` label above it.
- Extra sounds: `crickets`, `murmurs` and `shatters`.
Vault scene (see `videos/009-three-habits/reel.json`):
- `vault`: a bank-vault door with a combination dial, three indicator lights and a habit card below it.
- `spins`: one entry per turn, `{"s": start, "c": stop, "to": dial number, "dir": 1 or -1}` (times are seconds into the scene). Each stop lights the next light and shows the matching card from `habits` (`title`, `tip`).
- `handle` (seconds): the handle turns and the bolts slide back. `open`: the door swings past its hinge and light pours out.
- `unlock`: the two lines shown inside the open vault (small, then big).
- Vault sounds come from `ticks`, `rolls`, `clicks`, `clanks` and `creaks`.
Dot swarm (see `videos/010-every-dot-a-career/reel.json`):
- `"swarm"` draws `n` dots (10,000 by default) as a layer behind the text scenes.
- `grow`: one dot appears at `seed`, keeps dividing from `t0` and fills a sunflower spiral (`cx`, `cy`, radius `r`) by `t1`. `pace` sets how quickly the divisions speed up. The dot pulses on the music's `heartbeats`.
- `year`: a year counter (`from` to `to`, with a small `label`) that rolls while the dots grow.
- `shapes`: what the dots fly into, in time order. Each entry has `t`, `dur` and `spread` (random start delay) and one of these:
  - `text`: a big Anton word or number centred on `cy`, with height `h` and an optional max width `w`
  - `sunflower`: `{cx, cy, r, hole}`, which leaves an empty space in the middle
  - `implode`: `[x, y]`, where every dot rushes into one point
  
  Add `"burst": 1` to make the dots explode outward before they reform.
- `shiver`: `[[from, to]]` windows where the dots tremble more and more.
- `you`: `{from, t, x, y}` shows a blinking empty slot from `from`, then a white dot pops in at `t`.
- Text scenes can take `"maxSize"` to keep their lines smaller.
- Sound: `shimmers` (`[[from, to]]`) adds glittering bell grains for flying dots.
Habit tracker (see `videos/011-sunday-one-percent/reel.json`):
- `"tracker"` is a layer behind the text scenes with four parts:
  - `week`: a Monday-to-Sunday strip at height `y`, shown during the `show` windows. Monday to Saturday are ticked. Sunday blinks "TODAY" until `sundayTick`, then it gets a tick and a 🔥 7/7 badge.
  - `ring`: `{t0, t1, cx, cy, r}` draws a 24-hour ring with a glowing 1% slice ("1% OF YOUR DAY", "14 MIN").
  - `year`: `{t0, fill: [from, to], cy, counterY}`. The week flies into the first week of January and the year's 365 tiles light up, speeding up, with a "DAY n" and 1.01^n counter.
  - `curve`: `{t0, dur, t1}`. The tiles fly into a compounding curve (1% better versus 1% worse).
- A scene with no `lines` shows only the layers behind it.
- `"hits": true` on an `impact` scene makes each line land on its own `stagger` beat.
- Sound: `birds` (`[[from, to]]`) adds Sunday-morning birdsong.
Road builder (see `videos/012-build-the-road/reel.json`):
- `"roads"` is a layer with its own camera, behind the text scenes, until `until`.
- `lanes`: `{x0, dx, n, top, bottom, spacing, step}`. Identical lanes with grey dots marching down one `spacing` per `step` seconds.
- `builder`: `{lane, y0, at, side, look, walk}`. One dot in `lane` turns gold at `at`, steps `side` px out of line, pulses during `look`, then walks up to the grid's top edge during `walk`. Pick `y0` so the dot is where you want it at `at`.
- `road`: `{start, tiles, pitch, first, t0, every, amp, wave}`. The first tile lands at `first`. The rest land every `every` seconds from `t0`, along a winding line (`amp`, `wave`) from `start`, and the builder walks one tile behind the newest.
- `summit` (seconds): the builder steps onto the top and a flag pops up.
- `cam`: `{follow, hold, summitY, zoom: [from, to, scale, topY]}`. From `follow`, the camera keeps the builder at screen height `hold`, then frames the summit at `summitY`, then zooms out so the road's top sits at `topY`.
- Sounds: `steps` (`[[from, to]]`, a crowd marching on the beat) and `stones` (`[[t, midi]]`, a pitched stone knock for each tile).
Footage: your own photos and clips (see `videos/013-pallavi-promotion/reel.json`):
- `"footage": {"cuts": [...], "grade": "<ffmpeg filters>"}` replaces the animated background with real footage.
- Each cut is `{t0, t1, src, in, speed, zoom: [from, to], pan: [[x, y], [x, y]], ease, punch, fadeIn, fadeOut, blur, dim, fit}`:
  - `src` is a photo or video in the media folder. That is `--media <dir>`, or by default `<reel folder>/media`, which git ignores.
  - `in` (seconds) is where the clip starts.
  - The image always covers the frame. `zoom` and `pan` (image fractions to keep centred) give it a Ken Burns move.
  - `ease` is `out` or `inout` (linear by default). `punch` is the small zoom kick on the cut (default 0.04).
  - `fit: "contain"` shows a landscape clip full-width over a blurred copy of itself.
  - Where no cut covers a moment, such as the end card, the brand background shows.
- render.js decodes the cuts to frames first, with a light denoise and sharpening for phone clips. Text scenes over footage get a soft dark band behind them; turn it off with `"noBand": true`, or set its strength with `"band"`.
- `"confettiY"` sets where `confetti` bursts from (default 860).
- Sound: `applause` (`[[from, to, gain]]`) adds a room of clapping hands.
- Sound: `bells` (`[[time, pitch_hz, gain]]`) rings a brass temple bell, for pujas and openings.
- Sound: `limit` (default 0.6) sets the final limiter ceiling. Use 0.5 for a dense mix with long drum sections, which overshoots more after AAC.
- Scenes can show a `chip` (a pill label) at `chipY`; long chip text shrinks to fit. A `day` counter can be relabelled with `label` (e.g. "PROMOTIONS"), and `countDur` sets how long it counts.
- `"confetti"` entries can be `[time, y]` to burst from a set height instead of `confettiY`.
- `"journey"`: `{t0, t1, y, stops: [{t, label}]}` draws a strip of stops along the top that fills as the story reaches each one (keeps viewers watching to the last stop).
- `"map"`: state outlines (Telangana + Andhra Pradesh, from `assets/map-ts-ap.json`, made by `make_map.py` from Natural Earth) with cities that pop in order at their `t`, a dashed route between them, labels (`dx`, `dy`, `align`) and a counter (`one`, `label`, `sub`). See `videos/019-four-offices-hype/reel.json`.
- Text scenes can take `"sub"` (a small line under the last line, e.g. an organisation) and `"cap"` (a size cap that overrides the style default, e.g. a big one-line city name in an `impact` scene).
Optional extras: `"day": [from, to]` counter, `"progress"` journey bar, `"grid": true` dot background, `"dropAt"` (seconds) for when the music drops.
Use `"gold": [i]` to make line `i` gold.

## Covers and thumbnails
`node poster.js <cover.json> <out.png>` draws a still with the same fonts and colours (see `videos/019-four-offices-hype/cover.json`). The spec has:
- `tiles`: photos placed in rectangles, `{src, rect: [x, y, w, h], zoom, pan, dim, filter}`. A clip works too, with `at` (seconds) for the frame to use.
- `bands`: dark bands for text, `{y0, y1, a, fade}`.
- `seams`: gold divider lines, `[x0, y0, x1, y1]`.
- `items`, drawn in order: `{anton | mont: text, size, x, y (baseline), align, gold, glow, spacing, maxW}`, `{pill: text, x, y, size}` and `{logo: true, x, y, w}`.
- `map` (optional): the map layer, drawn at `map.at`.

Instagram's profile grid shows the middle 3:4 of a Reel cover (y 240 to 1680 on a 1080×1920 cover), so keep faces and text inside that.

## Files
- `reel.html`: the canvas renderer (`setup(cfg)`, `frame(t)`)
- `render.js`: drives Chromium and pipes frames into ffmpeg
- `poster.js`: renders a still cover or thumbnail from a poster spec
- `music.py`: synthesizes the soundtrack from the `music` cue sheet
- `make_logo.py`: cuts the logo mark out of `brand/logo.png` and saves it as `assets/logo-mark.png`
