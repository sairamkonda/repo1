# 019: 4 new cities in 15 months

- **Format:** 9:16, 1080×1920, 30 fps, 52 s.
- **The story:** a congratulations reel. Four new cities opened between September 2025 and December 2026, and the ground-level leaders who rose to assistant manager and took charge there are the heroes. Each city gets two kinds of card: **CONGRATULATIONS** for the people who opened it, and **LEADERS WHO TOOK CHARGE** for the ground-level leaders.
- **Credit:** the video never says "we opened" or "under Fortune Global". Fortune Global appears once, as "THE FORTUNE GLOBAL FAMILY KEEPS GROWING", plus the watermark and the end card. This is what the owner asked for. The map follows the route from city to city, not out from a head office.
- **Watermark:** the translucent **FGO** drifts across the whole video.
- **Built for retention:**
  - Text is on screen from the first frame.
  - Cuts land every 0.5 to 2.5 s, and every city name lands on a hit.
  - A journey strip across the top (KARIMNAGAR · GUNTUR · MAHABUBNAGAR · VIZAG) fills as each city arrives, so viewers stay for the last stop.
  - The map pays it off: a counter climbs to **4 NEW CITIES IN 15 MONTHS**.
  - The names come back in a roll call before the call to action.
- **Footage:** the owner's photos, clips and posters for all four cities, in `media/`. That folder is not in git.
  - The Karimnagar photos came as iPhone HEIC files, converted to JPEG with `pillow-heif` and resized to 2000 px.
  - The Vizag shots are crops of the expansion poster: the header and each leader's photo.
  - The poster's "1 January 2027" strip is not used, because the owner gave the date as Dec 2026.
- **Map:** the Telangana and Andhra Pradesh outlines come from Natural Earth (public domain), via `tools/reel/make_map.py`.
- **Made with:** `tools/reel` (free, local), with the `footage` layer, the new `journey` strip, `map` layer and `sub` lines, plus `applause` and `bells`.
- **Render:** `cd tools/reel && node render.js ../../videos/019-four-offices-hype/reel.json /path/out.mp4`

## Names and facts (from the owner)
| # | City | Opened | Organisation | Congratulations | Leaders who took charge |
|---|---|---|---|---|---|
| 01 | Karimnagar | Sep 2025 | Landmark Global × Gallantry Group | Hanumantha Rao & Rahul Choudhary | Rohith (Gallantry), Shanthaiah, Pallavi, Bhargav (Landmark) |
| 02 | Guntur | Jul 2026 | Century Global Organisation | Umakanth (Lorven Organisation) & Goguloth Suresh (Century Global Organisation) | – |
| 03 | Mahabubnagar | Dec 2026 | Experts Group | Hanumantha Rao & Kiran Raja | Shanthaiah (Asst Manager, Landmark Global), Kumar (Crew Leader, Experts Group) |
| 04 | Visakhapatnam | Dec 2026 | The Gallantry Organisation × The Alpha Group | Rahul Choudhary & Satya Sainath | – |

- Rahul Choudhary in Karimnagar and Vizag is the same person, as the owner confirmed. That is why the video says "FROM KARIMNAGAR TO VIZAG".
- Names sit on text cards over group shots, never on one face. Rahul Choudhary and Satya Sainath are the exception: they are named on their own photos, because the poster labels them.

## Script (120 BPM, E minor intro into G major)
| Time | Footage | On screen | Sound |
|---|---|---|---|
| 0–2 s | Half-second flashes from every city | SEP 2025 → DEC 2026 · **4 NEW CITIES.** | Ticking hats, a thump |
| 2–4 s | Four more flashes | **15 MONTHS.** | Riser, a beat of silence |
| 4–6 s | Experts Group team photo | IT STARTED **AT GROUND LEVEL.** | Drop: impact, chord stab, full beat |
| 6–8 s | Thumbs up at the sign, Karimnagar cabin | LEADERS WHO SET **HIGH BARS.** | Beat |
| 8–16 s | **Karimnagar:** the cabin, the puja, the team at the altar, the team at the desk | 01 · SEP 2025 · **KARIMNAGAR** → CONGRATULATIONS **HANUMANTHA RAO & RAHUL CHOUDHARY** → LEADERS WHO TOOK CHARGE: **ROHITH, SHANTHAIAH, PALLAVI, BHARGAV** (one per beat) | Hit, temple bell, a knock per name |
| 16–22 s | **Guntur:** the ribbon falls on the beat (confetti), the crowd | 02 · JUL 2026 · **GUNTUR** → CONGRATULATIONS **UMAKANTH** · Lorven Organisation → **GOGULOTH SURESH** · Century Global Organisation | Hit, applause on the ribbon |
| 22–30 s | **Mahabubnagar:** the Experts Group sign, the puja, the sign group, the teams, the puja queue | 03 · DEC 2026 · **MAHABUBNAGAR** → CONGRATULATIONS **HANUMANTHA RAO & KIRAN RAJA** → LEADERS WHO TOOK CHARGE: **SHANTHAIAH** · Asst Manager, **KUMAR** · Crew Leader | Hit, temple bell |
| 30–36 s | **Vizag:** the poster header, Rahul's photo, Satya's photo | 04 · DEC 2026 · **VISAKHAPATNAM** → **RAHUL CHOUDHARY** → **SATYA SAINATH** → FROM KARIMNAGAR **TO VIZAG.** | Hit, then riser and a beat of silence |
| 36–40 s | Map: Karimnagar → Guntur → Mahabubnagar → Vizag, with dates | Counter 1 → **4 NEW CITIES IN 15 MONTHS** | Drop, a rising knock per city, applause |
| 40–42 s | Team shots from every city | FROM GROUND LEVEL: **ROHITH · SHANTHAIAH · PALLAVI · BHARGAV · KUMAR** (one per half-beat) | A knock per name |
| 42–44 s | Karimnagar and Experts Group teams | THEY SET HIGH BARS. **AND REACHED THEM.** | Confetti, applause |
| 44–46 s | One shot from each city | THE FORTUNE GLOBAL FAMILY **KEEPS GROWING.** | |
| 46–48 s | Walking in through the Experts Group door | SET YOUR BAR HIGH. **YOU COULD BE NEXT.** | Drums drop out |
| 48–52 s | Logo · **INVOKE THE ENTREPRENEUR IN YOU** · fortuneglobalorg.com/join-us | | Impact, final chord, fade |

## Captions

### Instagram Reels / Facebook
```
4 new cities. 15 months. 🚀
It started at ground level, with leaders who set high bars and reached them. 🔥

📍 Karimnagar (Sep 2025): Landmark Global × Gallantry Group
Congratulations Hanumantha Rao & Rahul Choudhary
Leaders who took charge: Rohith, Shanthaiah, Pallavi, Bhargav

📍 Guntur (Jul 2026): Century Global Organisation
Congratulations Umakanth (Lorven Organisation) & Goguloth Suresh

📍 Mahabubnagar (Dec 2026): Experts Group
Congratulations Hanumantha Rao & Kiran Raja
Leaders who took charge: Shanthaiah (Asst Manager), Kumar (Crew Leader)

📍 Visakhapatnam (Dec 2026): The Gallantry Organisation × The Alpha Group
Congratulations Rahul Choudhary & Satya Sainath

The Fortune Global family keeps growing. Set your bar high: you could be next. 💪
fortuneglobalorg.com/join-us

#FortuneGlobal #4NewCities #Karimnagar #Guntur #Mahabubnagar #Vizag #Leadership #FromGroundLevel #InvokeTheEntrepreneurInYou #Growth
```

### YouTube Shorts
- **Title:** `4 New Cities in 15 Months 🚀 #shorts`
- **Description:**
```
Karimnagar, Guntur, Mahabubnagar and Visakhapatnam: four new cities, opened by leaders who started at ground level and set high bars.
Congratulations to every leader. The next could be you: https://fortuneglobalorg.com/join-us

#shorts #leadership #growth #karimnagar #guntur #mahabubnagar #vizag
```

## Cover / thumbnail
`cover.json` is the recipe: Karimnagar, Guntur (the ribbon moment), Mahabubnagar and Vizag (Rahul Choudhary and Satya Sainath) in four tiles, with a giant gold **4** and **NEW CITIES · IN 15 MONTHS** in the middle and a numbered label on each city. Faces and text sit inside the middle 3:4, so the profile grid crop still works.
Render it with `cd tools/reel && node poster.js ../../videos/019-four-offices-hype/cover.json /path/cover.png`.

## Posting tips
- Pin it to the top of the profile. Post 017 (Experts Group opening) and 018 (Century Global opening) as follow-ups.
- Tag every organisation and person named. The more of them who reshare it, the further it goes.
- **Cover:** on Instagram and Facebook, tap *Edit cover* and then *Add from camera roll*, and pick the cover image. YouTube Shorts may only let you pick a frame from the video: use about 38.5 s (the map with **4 NEW CITIES**).
- The music, bells and applause are synthesized and copyright-free. To use a trending song instead, mute the reel's sound in the Instagram editor and add the song there.
