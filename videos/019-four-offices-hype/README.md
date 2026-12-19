# 019: 4 new offices (hype)

- **Format:** 9:16, 1080×1920, 30 fps, 40 s. A hype cut of the four new offices under Fortune Global Organisation: a fast hook, a drop, one section per office (OFFICE 01 to 04), a counter to 4 NEW OFFICES and the Join Us end card.
- **Watermark:** the translucent **FGO** drifts across the whole video.
- **Footage:** the owner's photos, clips and posters for all four offices, gathered into `media/`. That folder is not in git. The Karimnagar photos came as iPhone HEIC files: they were converted to JPEG with `pillow-heif` and resized to 2000 px. The Vizag shots are crops of the expansion poster: the VIZAG header, each leader's photo (stray poster text beside the faces blurred out) and the beach strip with the opening date.
- **Who is named:**
  - **Kiran Raja** (owner, Experts Group): over the sign pan and the group of five at the sign.
  - **Goguloth Suresh** (owner, Century Global): over the crowd.
  - **Rahul Choudhary** and **Satya Sainath**: on their own photos, because the poster labels them.
  - No one is named for Karimnagar (the owner gave no name), and the man in the kurta is not named.
- **Facts used, from the owner's posters:** Karimnagar is "Landmark, Global & Gallantry Group" (opened 27 September 2025). Vizag is The Gallantry Organisation × The Alpha Group, with operations from 1 January 2027 (the date shows on the poster strip in the video). No time span is claimed, so add one only if it is right (see the posting tips).
- **Made with:** `tools/reel` (free, local), with the `footage` layer, tag chips, the `day` counter relabelled "NEW OFFICES", `applause` and `ticks`.
- **Render:** `cd tools/reel && node render.js ../../videos/019-four-offices-hype/reel.json /path/out.mp4`

## Script (120 BPM, E minor intro into G major)
| Time | Footage | On screen | Sound |
|---|---|---|---|
| 0–2 s | Half-second flashes: Century ribbon, Experts team, Karimnagar team, the Experts sign | THEY SAID **SLOW DOWN.** | Ticking hats, thumps on the words |
| 2–4 s | Century cabin, Karimnagar cabin, the Vizag poster, the Experts sign group | WE OPENED **4 NEW OFFICES.** | Riser, a beat of silence |
| 4–6 s | The Experts Group team photo | FORTUNE GLOBAL **IS GROWING** slams in, with flash and confetti | Drop: impact, chord stab, full beat |
| 6–12 s | Karimnagar: the team at the altar, the puja with the priest, the cabin, thumbs up | Chip: OFFICE 01 · LANDMARK GLOBAL & GALLANTRY GROUP · **KARIMNAGAR** · then NEW CITY. **NEW TEAM.** | Beat |
| 12–18 s | Experts Group: the sign pan, the five at the sign, the office, the puja, the team | Chip: OFFICE 02 · **EXPERTS GROUP** · OWNER · KIRAN RAJA · then BOLD COLOURS. **BOLDER DREAMS.** | Beat |
| 18–24 s | Century Global: the ribbon falls (confetti), walking in, the crowd | Chip: OFFICE 03 · **CENTURY GLOBAL** ORGANISATION · then OWNER · **GOGULOTH SURESH** | Impact on the ribbon, applause |
| 24–30 s | Vizag: VIZAG, HERE WE COME! · Rahul Choudhary · Satya Sainath · the beach strip with 1 January 2027 | Chip: OFFICE 04 · GALLANTRY × ALPHA GROUP · **VISAKHAPATNAM** · the two leaders · A BIGGER VISION. **A STRONGER TEAM.** | Beat, then riser and a beat of silence |
| 30–34 s | One shot from each office | Counter 1 → **4** NEW OFFICES · ONE FAMILY. ONE VISION. | Drop: a rising knock per number, applause |
| 34–36 s | Walking in through the Experts Group door | THE NEXT OFFICE **COULD BE YOURS.** | |
| 36–40 s | Logo · **INVOKE THE ENTREPRENEUR IN YOU** · fortuneglobalorg.com/join-us | | Impact, final chord, fade |

## Captions

### Instagram Reels / Facebook
```
They said slow down. We opened 4 new offices. 🚀🏢

📍 Karimnagar: Landmark Global & Gallantry Group
📍 Experts Group: owner Kiran Raja
📍 Century Global Organisation: owner Goguloth Suresh
📍 Visakhapatnam: The Gallantry Organisation × The Alpha Group (operations from 1 January 2027)

4 new offices. One family. One vision. Fortune Global is growing, and the next office could be yours. 🔥
Join us: fortuneglobalorg.com/join-us

#FortuneGlobal #4Offices #Expansion #GrandOpening #InvokeTheEntrepreneurInYou #Karimnagar #Vizag #NewOffice #Growth #Hyderabad
```

### YouTube Shorts
- **Title:** `4 New Offices. One Family. 🚀 #shorts`
- **Description:**
```
Fortune Global Organisation keeps growing: Karimnagar, Experts Group, Century Global Organisation and Visakhapatnam.
The next office could be yours: https://fortuneglobalorg.com/join-us

#shorts #expansion #grandopening #newoffice #growth
```

## Posting tips
- Pin this one to the top of the profile, and post 017 and 018 as follow-ups.
- Tag every organisation and person named.
- Best cover frame: about 4.5 s (FORTUNE GLOBAL IS GROWING) or about 31.5 s (4 NEW OFFICES).
- **Adding a time span:** a line such as "4 OFFICES IN 90 DAYS" makes it hit harder, but only if it is true. The Karimnagar poster says 27 September 2025, so check the dates first. Change the second scene in `reel.json`.
- The music and applause are synthesized and copyright-free. To use a trending song instead, mute the reel's sound in the Instagram editor and add the song there.
