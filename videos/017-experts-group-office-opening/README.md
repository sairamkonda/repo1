# 017: Experts Group office opening

- **Format:** 9:16, 1080×1920, 30 fps, 37 s. Opens calm on the puja with temple bells, drops on the office sign with GRAND OPENING, tours the new office, congratulates the owner, then the team photos and the Fortune Global Join Us end card.
- **Uses everything the owner sent:** all 9 photos and the 3 videos (the office tour came twice, as identical files, so it is used once).
- **Watermark:** the translucent **FGO** drifts across the whole video.
- **Who is named:** only the owner, **Kira Raja**, as the owner wrote it. The name sits over group shots (the five at the sign, then the three seated at the puja), never over one face, because the photos don't say which person is the owner.
- **Footage:** from the owner's uploads, linked into `media/`. That folder is not in git.
- **Made with:** `tools/reel` (free, local), with the `footage` layer, tag chips, `applause` and the new `bells` (a synthesized temple bell).
- **Render:** `cd tools/reel && node render.js ../../videos/017-experts-group-office-opening/reel.json /path/out.mp4`

## Script (120 BPM, D major)
| Time | Footage | On screen | Sound |
|---|---|---|---|
| 0–3 s | The puja altar with lamps and offerings · hands together on the kalash | EVERY BIG DREAM **STARTS WITH A BLESSING.** | Temple bells, a low drone |
| 3–6 s | The pumpkin and coconut at the door · prasad on the floor | TODAY, A NEW **CHAPTER BEGINS.** | Bells, riser, a beat of silence |
| 6–8 s | The camera pans across the Landmark Global and Experts Group sign | GRAND **OPENING** slams in, with flash and confetti | Drop: impact, chord stab, full beat |
| 8–10 s | Walking into the colourful office · the seating | Chip: EXPERTS GROUP · NEW OFFICE. **NEW ENERGY.** | Beat, applause |
| 10–16 s | The office tour: training room, reception, cabins, the colour-block walls | SPACE TO LEARN. **ROOM TO GROW.** · BUILT FOR **BIG DREAMS.** | Beat |
| 16–19.5 s | The five at the sign · the three seated at the puja | Chip: CONGRATULATIONS · **KIRA RAJA** · OWNER · EXPERTS GROUP | Breakdown, a bell, applause |
| 19.5–22 s | Thumbs up at the sign · the sign close up | THE VISION NOW **HAS AN ADDRESS.** | Riser, a beat of silence |
| 22–26 s | The two big team photos | NEW SPACE. **SAME HUNGER.** | Drop again: impact, confetti |
| 26–30 s | The team in line for the puja · bowing at the altar | BLESSED. BOLD. **READY TO RISE.** | Beat, a bell |
| 30–33 s | Walking in through the office door | THE DOORS ARE OPEN. **WALK IN.** | Applause |
| 33–37 s | Logo · FORTUNE GLOBAL ORGANISATION · **INVOKE THE ENTREPRENEUR IN YOU** · fortuneglobalorg.com/join-us | | Impact, final chord, fade |

## Captions

### Instagram Reels / Facebook
```
A new home for big dreams. 🏢✨

Congratulations to Kira Raja and the whole Experts Group team on the grand opening of your new office! 🎉
It started with a puja and a blessing, and the doors are now open. 🙏

New space. Same hunger. Here's to the next chapter. 🚀
Want to grow with us? fortuneglobalorg.com/join-us

#GrandOpening #NewOffice #ExpertsGroup #FortuneGlobal #InvokeTheEntrepreneurInYou #NewBeginnings #Hyderabad #TeamGoals #LandmarkGlobal
```

### YouTube Shorts
- **Title:** `Grand Opening: Experts Group's New Office 🎉 #shorts`
- **Description:**
```
Congratulations to Kira Raja and the Experts Group team on opening their new office. The puja, the tour and the team.
Grow with us: https://fortuneglobalorg.com/join-us

#shorts #grandopening #newoffice #newbeginnings #teamgoals
```

## Posting tips
- Tag Experts Group and Kira Raja.
- Best cover frame: about 6.5 s (GRAND OPENING over the sign) or about 23 s (the team photo).
- The music, bells and applause are synthesized and copyright-free. To use a trending song instead, mute the reel's sound in the Instagram editor and add the song there.
- **Check the name spelling:** the owner wrote "kira raja". If it should be "Kiran Raja" or another spelling, change the line in `reel.json` and the captions.
