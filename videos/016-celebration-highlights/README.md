# 016: Promotion Day highlights (the whole celebration)

- **Format:** 9:16, 1080×1920, 30 fps, 52 s. A montage of the whole day: the ceremony, the cake, the speeches and the team lunch. Cuts land on the beat. Gold titles, synthesized music and applause, and the Fortune Global end card with the Join Us link.
- **Uses everything the owner sent:** all **11 photos and 18 clips** from both batches (the first 6 photos and 14 clips, then 5 sharper photos and 4 clips of the cake cutting and the team lunch).
- **Daytime:** the event was in the day, so the titles read ONE DAY and PROMOTION DAY.
- **Watermark:** the translucent **FGO** drifts across the whole video.
- **Who is named:** Pallavi over her own shots. Madhu, Kumar and Arun only over group shots, where all three new crew leaders are together. The man in the maroon suit, the stage speakers and the people at lunch are not named.
- **Footage:** from the owner's uploads, linked into `media/`. That folder is not in git.
- **Made with:** `tools/reel` (free, local), with the `footage` layer, a `day` counter relabelled "PROMOTIONS", tag chips and `applause`.
- **Render:** `cd tools/reel && node render.js ../../videos/016-celebration-highlights/reel.json /path/out.mp4`

## Script (120 BPM, A minor intro into C major)
| Time | Footage | On screen | Sound |
|---|---|---|---|
| 0–2 s | The crowd clapping · the wide hall | ONE DAY. **ONE TEAM.** | Applause, thumps on the words |
| 2–4 s | The leader walking down the hall between the lines of people · the hall from behind the crowd | CELEBRATING **OUR PEOPLE.** | Applause, riser, a beat of silence |
| 4–6 s | The six men lighting sparklers on the three cakes | PROMOTION **DAY** slams in, with flash and confetti | Drop: impact, chord stab, full beat |
| 6–8 s | The whole team making finger hearts | THIS IS WHAT **GROWTH LOOKS LIKE.** | Beat |
| 8–12 s | Pallavi's speech · her sparkler cake · receiving the plaque | Chip: LANDMARK GLOBAL ORGANISATION · **PALLAVI** · ASSISTANT MANAGER | Beat |
| 12–16 s | Pallavi with the plaque (close-up) · her speech · the plaque · cake | HARD WORK. **RECOGNISED.** | Shimmer |
| 16–20 s | The six men at the three cakes · sparklers · cake feeding · cake cutting | Chip: FORTUNE GLOBAL · EXPERTS GROUP · MADHU, KUMAR & ARUN · **CREW LEADERS** | Impact, applause |
| 20–24 s | The six cutting the cakes · the posed group · sparklers | NEW ROLES. **BIGGER DREAMS.** | Beat |
| 24–28 s | The four speeches: hall floor, stage, stage, Pallavi's second angle | THEIR STORY. **THEIR STAGE.** | Breakdown: pads and plucks only, riser |
| 28–32 s | Cake cutting · the leader cheering at the cakes · cake feeding · the standing group | SWEET **SUCCESS.** | Drop again: impact, applause, confetti |
| 32–36 s | Landmark Global office lunch · serving the food · big smiles | Chip: THE CELEBRATION CONTINUES · WIN TOGETHER. **FEAST TOGETHER.** | A brighter groove (F, G, Em, Am) |
| 36–38.5 s | Thumbs-up into a finger heart · the trophy shelf | (no text, let the moment play) | Shimmer |
| 38.5–42 s | Lunch with the plaque on the table · the team at the tables · the world map | ONE TEAM. **ONE TABLE.** | Riser |
| 42–44.5 s | The laughing group | Counter 1 → **4** PROMOTIONS · 3 TEAMS. ONE FAMILY. | A rising knock for each number |
| 44.5–48 s | The lineup with certificates · the whole team posed | YOUR NAME **COULD BE NEXT.** | Applause |
| 48–52 s | Logo · FORTUNE GLOBAL ORGANISATION · **INVOKE THE ENTREPRENEUR IN YOU** · fortuneglobalorg.com/join-us | | Impact, final chord, fade |

## Captions

### Instagram Reels / Facebook
```
One day. One team. 4 promotions. 🎉🏆

👏 Pallavi, Assistant Manager at Landmark Global Organisation
👏 Madhu, Crew Leader at Fortune Global Organisation
👏 Kumar & Arun, Crew Leaders at Experts Group

Cake, speeches, and a team lunch to finish. We win together and we feast together. 🍛
3 teams. One family. And your name could be next. 🚀
Start your journey: fortuneglobalorg.com/join-us

#PromotionDay #Congratulations #FortuneGlobal #InvokeTheEntrepreneurInYou #TeamCelebration #CareerGrowth #Leadership #LandmarkGlobal #ExpertsGroup #Hyderabad
```

### YouTube Shorts
- **Title:** `Promotion Day: 4 Promotions, 3 Teams, 1 Family 🎉 #shorts`
- **Description:**
```
Highlights from our promotion celebration: Pallavi (Assistant Manager), Madhu, Kumar and Arun (Crew Leaders), and the team lunch after.
Your name could be next: https://fortuneglobalorg.com/join-us

#shorts #promotion #teamcelebration #careergrowth #leadership
```

## Posting tips
- Post this **after** the three individual reels (013, 014, 015), as the wrap-up, and tag everyone named.
- At 52 s it fits Instagram Reels, Facebook Reels and YouTube Shorts (all allow 60 s or more).
- Best cover frame: about 4.5 s (PROMOTION DAY with confetti), about 12.5 s (Pallavi with the plaque) or about 43 s (4 PROMOTIONS).
- The music and applause are synthesized and copyright-free. To use a trending song instead, mute the reel's sound in the Instagram editor and add the song there.
- **Pallavi's title:** the plaque reads "Promotion to Assistant **Owner**". The reel says Assistant Manager, as in the owner's brief. Change one line in `reel.json` (and the captions) if the plaque wording is the one to use.
