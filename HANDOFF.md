# HANDOFF - shared status between the PC session and the cloud session ("Video editing capabilities")

Desmond (Nov 21): the two sessions work hand in hand. PC on -> the PC session (Desmond's laptop, "Dex Edits video quality
review") does the jobs. PC off -> the cloud session does them. BOTH read this file first and update it (top section) before
stopping, then commit + push. A cloud session cannot message the PC session back, so THIS FILE is how it reports.

## Report everything (Desmond, Nov 21)
Every action either session takes (download, render, post scheduled/swapped/deleted, comment reply, campaign step, rule
change) gets ONE line in the Status section with the time, then commit + push right away - not only at the end. Start of
every session: `git pull`, read the Status lines written by the other session since your last entry, and tell Desmond what
it did.

## How to pick up
- Rules: ANALYSIS.md (read first), EDITING_RULES.md "NOV 17 RULES" (15-20 s, cold open on the payoff, hook + question +
  👇 captions, F1/MotoGP first, no NASCAR on YouTube), CLAUDE.md (posting, Zernio account IDs, CTA wording).
- Schedule + post IDs: WEEK_NOV16.md. History: POSTED.md. Paid campaigns: CAMPAIGNS.md. Winter plan: OFFSEASON_PLAN.md.
- Sources and the rendered files live on the PC (work/out, sources/); the cloud session works from this repo + the official
  YouTube highlights. Finished videos go in videos/ (GitHub raw URL = the Zernio media URL).

## Status - newest on top
- Tue 1 Dec ~08:40 Lagos (cloud): Desmond asked to shut everything down. Cloud scheduled tasks PAUSED (not deleted): slot check trig_015PRXFmuq8kJxYFoLWALJ3x and Fri FP1 reminder trig_01XjMoCNYfCFf4NskfecLnV2. Fri 18:00 F1 slot is EMPTY unless the PC fills it. Posts already in Zernio (Tue-Fri 12:00) still go out.
- Tue 1 Dec ~08:35 Lagos (cloud): BATCH DONE - F1 channel filled Tue 08:00 -> Fri 12:00 (YT / TT, Zernio): Wed 12:00 DP Abu Dhabi 2025 Norris v Tsunoda 6b0e60b262f9c7f861904c60 / 6b0e60bdcc08bff4efd5d3b2; Wed 18:00 DQ Mercedes different league 6b0e6179cc08bff4efd5d68c / 6b0e6184ea20afeaa2ca946b; Thu 08:00 DR Abu Dhabi 2021 miracle 6b0e629ab7b7747940005def / 6b0e62a5b821142632d11608; Thu 12:00 DT Alonso battery 6b0e63f9103bd69ddbc8d6be / 6b0e6451de450ccc8647e988; Thu 18:00 DS Abu Dhabi 2025 Max wins Lando champion 6b0e634f1b64d8e99e273adf / 6b0e635a78095a3e154576b6; Fri 08:00 DU Lando champion radio 6b0e64ee49f8cf83ade8b3c4 / 6b0e6506bd1aabddfddfa8c9; Fri 12:00 DV time to crown a champion 6b0e787c22af0313500e630f / 6b0e78889399abc39f4cdd6e. Fri 18:00 = FP1 edit, reminder set for Fri 15:45 Lagos (trig_01XjMoCNYfCFf4NskfecLnV2). MotoGP not used (motogp.com dl script lost in the cloud). Football slots not filled (no cloud source).
- Tue 1 Dec ~06:50 Lagos (cloud, Desmond: "do the rest of the videos till Friday evening"): batch for the F1 channel. Scheduled so far (YT / TT): Tue 08:00 DL Hamilton "really painful" 6b0e59bb318151063512ea63 / 6b0e59ca01fd5a8aab736c2f; Tue 12:00 DM Abu Dhabi 2021 last lap 6b0e5cc0a02cd6a793393bb0 / 6b0e5ccb5ae1d24cb466669d; Tue 18:00 DN Abu Dhabi 2025 Piastri outside 6b0e5e9179c42635fc3cd947 / 6b0e5e9c79c42635fc3cd972; Wed 08:00 DO Max stones 6b0e5fa7268f4f722d033e4a / 6b0e5fb2268f4f722d033e7d. More to follow (PC: do not post these slots). Disk: old videos (<Nov 20) removed from the cloud working tree with skip-worktree (still in git).
- Mon 30 ~17:00 Lagos (cloud slot check 18:00): F1 channel EMPTY -> made DK "Qatar GP | Russell: atrocious season" (engine/edit_dk_qatar26_russell_atrocious.py, 20.2 s, Russell interview + pit-stop shots, song #112). Scheduled 18:00 Lagos (17:00 UTC): YT 6b0da22c67e032aff864ca8c / TT 6b0da240d7801557ac1ac881. Football 18:00 empty.
- Mon 30 ~11:00 Lagos (cloud slot check 12:00): F1 channel EMPTY -> made DJ "Qatar GP | Kimi offered George the win" (engine/edit_dj_qatar26_kimi_offer.py, 20.6 s, radio audio over clean onboard/pit-wall shots + Kimi interview, song #112). Scheduled 12:00 Lagos (11:00 UTC): YT 6b0d494b9cd7b6843df89c6c / TT 6b0d49f9bddb402e7af77af8. Football 12:00 empty. Unused for 18:00: Russell "sums up the season... atrocious" interview (1883220784705841136).
- Mon 30 ~07:10 Lagos (cloud slot check 08:00): F1 channel was EMPTY -> made DI "Qatar GP | Team-mates clash on lap 1" (engine/edit_di_qatar26_lawson_lindblad.py, 22.2 s, formula1.com race start + Lindblad + Lawson interviews, song #112). Scheduled 08:00 Lagos (07:00 UTC): YT 6b0d139ac0b984d57f089217 (yt1440) / TT 6b0d13b0b9b26eaa059677b8. Football 08:00: empty (no cloud football source).
- Sun 29 ~20:45 Lagos (cloud): F1 QATAR RACE edit DH "Qatar GP | Russell's win lost in the pits" (engine/edit_dh_qatar26_race.py, 20.2 s, formula1.com Brightcove pit-stop + Antonelli finish clips, 720p downscaled band, runs <8 s, song #112). POSTED DIRECTLY: YT 6b0c7fc93041f84e482b62d6 (yt1440) / TT 6b0c7fdb9835e41ddb7ecc0c. Story for Mon 30: Russell pit-stop debris + Lawson/Lindblad lap 1 + Antonelli 10 wins.
- Sun 29 16:55 Lagos (cloud slot check 18:00): F1 channel FILLED (MotoGP Valencia DG, YT 6b0c3e5975c861be5d0421d3 / TT 6b0c3eb30a7976e95e777dc2, 17:00 UTC). Football channel EMPTY (nothing since Nov 28; no football source in the cloud) - left for the PC.
- Sun 29 ~16:05 Lagos (cloud): MotoGP Valencia race edit DG "Marc's last race | P2 to sign off" (engine/edit_dg_marquez_last_race_p2.py, 14.9 s, rider-parade interview quote + paddock shots; race clips were VideoPass-locked). Scheduled 18:00 Lagos (17:00 UTC) F1 channel: YT 6b0c3e5975c861be5d0421d3 (yt1440) / TT 6b0c3eb30a7976e95e777dc2.
- 11:05 Sun 29 (cloud check 12:00 slot) F1 channel was EMPTY -> made engine/edit_df_marquez_last_race.py (16.2 s, motogp.com free 1080p: final quali lap
  'this is it, enjoy this moment' + 'of course he does... another showstopper', outro = Ducati crew farewell signs; song #05 Montagem Kali).
  Files videos/2026-11-29-marquez-last-race-25(-yt1440).mp4. SCHEDULED 12:02 Lagos: YT 6b0bf88df29fb6171c65fd8e / TT 6b0bf890f4be4d165252846e.
  Football 12:00: NOT made (no football source in the cloud yet, usage) - Arsenal v City preview still open for the PC / next check.

- 06:55 Sun 29 (cloud check 08:00 slot) F1: filled (Russell pole YT 6b0b561e3df57006c1b17a1d / TT 6b0b562a6faf1ebad3e2725a, 07:00 UTC). Football: 08:00 not in FOOTBALL_PLAN (next = 10:00 Saturday controversy / Everton-Liverpool preview) -> the 10:53 check will make a 12:00 football post. Nothing created.

- 23:45 Sat (cloud) Added .claude/settings.json: allow rules for the Zernio tools (create/update/get/list posts, validate media, comments list/read/reply, analytics, follower stats, account health) so scheduled checks never wait for an approval click (Desmond asked). Delete is NOT allowed automatically.

### Sat 28 Nov ~21:30 Lagos (cloud session)
- 21:05 CREATED cloud reminders: daily slot check 06:53 / 10:53 / 16:53 Lagos (trig_015PRXFmuq8kJxYFoLWALJ3x), Sun 29 15:40 MotoGP Valencia race edit
  (trig_014DyEG3UEnUccTMwra8Qwwx), Sun 29 20:35 F1 Qatar race edit (trig_01MQZ66zSsrYGfPNkZqZaf1k).
- 21:20 RENDERED engine/edit_de_qatar26_russell_pole.py (13.8 s, song #163): Russell's 6th pole, a tenth clear of Antonelli, a week after Vegas.
  Source formula1.com 'Russell seals pole position' (1883132371857384368), 720p downscaled band. Files videos/2026-11-29-qatar26-russell-pole-25(-yt1440).mp4.
- 21:30 SCHEDULED Sun 29 08:00 Lagos (07:00 UTC, moved from 09:30 at 23:35 on Desmond's OK): YT 6b0b561e3df57006c1b17a1d / TT 6b0b562a6faf1ebad3e2725a.
- Sun 29 08:00 + 12:00 F1 slots and all football slots: still empty; the 06:53 / 10:53 checks will fill them.

- Sat 28 Nov (cloud) Read CLOUD_RUNBOOK.md + new commits. Football key: ZERNIO_FOOTBALL_KEY is present in the cloud environment (env variable) and `engine/zernio_post.py list` works (sees the 4 football posts). Slot-check reminders NOT created yet - waiting for Desmond's OK (usage).

- 05:10 Thu 26 Nov (cloud) Comment replies x8: YT Marquez champion x3 (8th for the 8th, GOAT, gladiator), YT Valencia (102 points comeback), YT Lando move (Russell again), YT Ferrari clash (Lewis retire -> tough night for Ferrari); TikTok Qatar penalty (too harsh -> would 5 s have been fair?), TikTok Lando move (world champion moves). Skipped: emoji-only, image-only, the Italian/Dorna flame threads under the Marquez post.

- 09:25 Sun (cloud) YouTube replies x2 on the Vegas race edit: "nothing Verstappen can do" -> "that line aged fast 😂🦁"; "Russell bottle job" -> "that late lock-up hurt 😬 tough end to a great fight". Stopped the race-highlights watcher (Desmond: usage high).

### Sun 22 Nov ~08:15 Lagos (cloud session)
- 08:05 Result (formula1.com race report): Max wins Vegas from pole; Russell swapped the lead with him many times; Russell locked up -> P9,
  Antonelli issue -> P4; Norris P2, Piastri P3. Full race highlights NOT up yet at 08:05 (a background check keeps watching).
- 08:05 Downloaded formula1.com clips (720p50): 'Russell and Verstappen trade lead' (1882531463419115202), 'Verstappen leads off the grid'
  (1882530768537215948).
- 08:10 RENDERED engine/edit_dd_vegas26_race.py (21.2 s, song #04 Legacy phonk): commentary "warp speed for Russell... George Russell leads
  in Las Vegas" + "here comes back Max Verstappen, round turn 17, sparks flying, retaking the lead"; banner LAS VEGAS GP | MAX WINS IT.
  720p shown as a DOWNSCALED 16:9 band (1080x608) inside the frame - no upscale. QC: commentary clear over the music (whisper check), levels ok.
- 08:15 PUBLISHED NOW (POST DIRECTLY rule): YT 6b0294821177e81d14b6c467 ("Las Vegas GP | Russell takes the lead, Max takes it back")
  / TT 6b02948d1177e81d14b6c49f. Files videos/2026-11-22-vegas26-race-max-wins-25(-yt1440).mp4.
- NEXT: 18:00 MotoGP Portimao race (~15:00 Lagos) - motogp.com race videos are probably VideoPass-locked; cloud will use any free clip.

### Sun 22 Nov 08:00 Lagos (cloud session)
- 08:00 PC silent since Sat 22:35 -> cloud STARTS the F1 Las Vegas race edit (formula1.com highlights, 720p - only F1 source the cloud can reach). Will post directly once QC passes.

- 05:55 Sun (cloud) TikTok reply on the Vegas quali post to "skill vs car": "the forever debate 😅 Max or Kimi for the win?". No other new comments (YouTube: none).

- 00:10 Sun (cloud) TikTok reply to Joshua Borland (Vegas week post, "where do u live if the race is on a Saturday"): "😂 you trying to watch it together? pull up, I've got the snacks 🍿🏁" (Desmond picked it). Never share Desmond's location in replies.

### Sat 21 Nov 23:30 Lagos (cloud session)
- 23:30 Comment replies x8: TikTok - Vegas quali hype ("let's hope for 2/2" -> Max took pole), Vegas week ("were u live" -> not live, edits),
  Norris champion x2 (comeback comment, "wish came true"); YouTube - Max 2016/Lewis 2026 x2 ("Lewis hit the wall", "figure out how Max did it"),
  Bathurst x2 ("I cried", "Tuff"). Skipped: 2 image-only comments.

### Sat 21 Nov 22:35 Lagos (PC session)
- 21:50 Desmond: v1 mood edit "not the same as the references, song too moody, they have MULTIPLE bikes". Measured the refs' music:
  bass-heavy instrumentals 89-125 BPM, loud - not a sad ballad.
- 22:26 RENDERED mood v2: packs/battles only (start funnel, pack through corners, three-wide, two-bike battles), no faces, no
  celebrations, no text; Montagem Kali (slowed), cut every 4 beats (~2.35 s), slow-mo, 16.2 s. (First try at every=6 ran 25 min -> stopped.)
- 22:33 DELETED v1 Sun 08:00 posts (YT 6b0200a4308ecb7edb59fb8f / TT 6b0200a643fb56d79b263199), SCHEDULED v2 Sun 22 08:00:
  YT 6b020ce19c9046eb10fce9eb / TT 6b020ce3e7cfa6d2603f9c95 (videos/2026-11-22-portimao-mood-v2-25.mp4).
- Mood renders are slow on the PC (AI slow-mo at 720x1280: ~15-18 min for 16 s) - start them early.

### Sat 21 Nov 21:40 Lagos (PC session)
- 20:45 Desmond sent 5 'mood' trackside TikToks (100-200K views) -> studied, saved as REFERENCES AE1-AE5 + EDITING_RULES "MOOD EDIT".
- 21:00 Desmond: "change tomorrow's edit to this type". NEW engine/mood.py: full-screen 9:16 at 720x1280, slow motion (RIFE),
  one cut per 2 beats, no text/commentary/banner, small DEX EDITS mark, end card.
- 21:30 RENDERED engine/edit_dc_portimao_mood.py (17.2 s, Purple Rain intro, 2025 Portimao footage).
- 21:38 DELETED the Sun 08:00 card hype (YT 6b01ef66dc03baa3505850c0 / TT 6b01ef68a6f03a00ca2f7dac) and SCHEDULED the mood edit
  Sun 22 08:00: YT 6b0200a4308ecb7edb59fb8f / TT 6b0200a643fb56d79b263199. Caption: "race day at portimao. who takes it? 👇".

### Sat 21 Nov 20:25 Lagos (PC session) - PC back online
- 20:10 Read the cloud's lines: Bezzecchi lap-record edit posted Sat 18:50; POST DIRECTLY rule noted.
- 20:12 Sun 08:00 plan changed: NO F1 race-day hype (the Vegas race ends ~07:00, before 08:00) -> MotoGP race-day hype instead.
- 20:19 RENDERED engine/edit_db_portimao_race_day.py (lyric cards, 15.0 s, Can I Ride) on 2025 Portimao race footage (vP51RMuSUsk):
  RACE DAY / BEZZECCHI pole + all-time lap record / MARC P2 on the grid / LAST YEAR Bezzecchi won here / RACE TODAY who takes it?
- 20:24 SCHEDULED Sun 22 08:00 (Desmond asked to post it tomorrow, not now): YT 6b01ef66dc03baa3505850c0 / TT 6b01ef68a6f03a00ca2f7dac.
- NEXT Sunday: 12:00 F1 Vegas race edit (F1 YouTube highlights ~07:00 - PC if on in the morning, else cloud);
  18:00 MotoGP Portimao race edit (race ~15:00 - PC if on in the evening, else cloud).

### Sat 21 Nov 18:40 Lagos (cloud session)
- 18:40 NEW RULE (Desmond): once an edit passes QC (picture + audio), PUBLISH IT DIRECTLY on both platforms (publish_now), then just tell Desmond it is live - no file to send. Added to CLAUDE.md (Posting).

### Sat 21 Nov 18:35 Lagos (cloud session)
- 18:05 motogp.com: today's sprint videos (sprint highlights, full sprint, 'Marc tumbles out of sprint', FP2/Q1/Q2) are VideoPass-only
  (403 user_not_granted). FREE today: 'Last 5 mins: Bezzecchi blazes to record-breaking pole' (1266837), onboard record lap (1266932),
  Q2 reactions (1266843). Downloaded the first two (1080p50) to the cloud scratch.
- 18:30 RENDERED engine/edit_da_bezzecchi_portimao_record.py (master.py, 21.8 s, song #162): Bez takes Marc's 2023 all-time lap record
  "by a whisker" + knocks Marc to P2 on the grid. Files: videos/2026-11-21-bez-portimao-record-25.mp4 (+ -yt1440). Pushed.
- 18:33 SCHEDULED Sat 18:50 Lagos (17:50 UTC): YT 6b01d5b2ae8ad5be91d943cc (title "Bezzecchi takes Marc's all-time Portimao lap record")
  / TT 6b01d5b69414bcef0cfb439d. Caption mentions Marc crashing out of the sprint (motogp.com headline) + "who wins tomorrow? 👇".
- NOT made: Sunday 08:00 race-day hype. Sunday plan if the PC is still off: F1 Vegas race edit from formula1.com (720p, only F1 source
  the cloud can reach) for 12:00; MotoGP race highlights will likely be VideoPass-locked -> cloud uses whatever free clip motogp.com has.

### Sat 21 Nov 17:55 Lagos (cloud session) - PC offline, cloud takes over (Desmond: "do your best edit and schedule it")
- 17:55 Zernio: Vegas quali (12:00) PUBLISHED on both. Nothing scheduled after it. PC logged nothing after 08:30.
- 17:55 START: MotoGP Portimao sprint edit (source: motogp.com official video, 1080p DASH - works from the cloud), NOV 17 rules,
  target post ~19:30 Lagos today (18:00 slot already missed).

### Sat 21 Nov 08:25 Lagos (cloud session) - log every action, one line each
- 08:25 Rule received (Desmond, via PC session): log EVERY action here right away (download, render, post scheduled/swapped/deleted,
  comment reply, campaign step, rule change); at session start pull + read the other session's lines and tell Desmond. Following it.
- 08:25 Pulled + read the PC lines: Vegas quali edit scheduled Sat 12:00 (YT 6b0147277fe923bccaec0fdb / TT 6b01472848ac025f65748ec4).
  Cloud did not touch it. (Correction: my entry below is timed "~08:45", real time was ~08:20 Lagos.)
- 08:25 Cloud actions so far today, all logged: none besides the HANDOFF status entry below. Nothing posted, swapped or deleted by cloud.
- Earlier cloud actions (before this rule), for the record: Nov 19 TikTok comment replies x1 (Max 2016/Lewis 2026 post); Nov 17 TikTok replies x4;
  Nov 14 poll check-in disabled (trigger) + CLAUDE.md poll rule removed + ANALYSIS.md added; Nov 15 "Make Mon16-Wed18 posts" trigger disabled.

### Sat 21 Nov 08:30 Lagos (PC session)
- DONE: Vegas quali edit scheduled Sat 12:00 (YT 6b0147277fe923bccaec0fdb / TT 6b01472848ac025f65748ec4).
- NEXT: MotoGP Portimao sprint edit for ~18:00 (highlights ~17:00); Sunday 08:00 race-day hype tonight.
- Note: the Claude app froze ~08:20 (app restart, not the PC); battery 41% discharging.

### Sat 21 Nov ~08:45 Lagos (cloud session)
- Read HANDOFF + rules. Zernio state at 08:45: Super Saturday v2 PUBLISHED on both platforms (08:00). NOTHING else is scheduled:
  Sat 12:00 / 18:00, all of Sunday and Monday are empty. The quali edit is not in videos/ yet (latest file = super-saturday-v2).
- I did NOT make the quali edit: no 1080p footage in the cloud container (formula1.com gives 720p only, YouTube downloads are
  blocked) and the Nov 17 rules need the PC engine. Cloud can do: schedule + caption + post IDs in Zernio once an edit is pushed
  (media = raw GitHub URL; YT <= 60 s), reply to comments, pull analytics, update WEEK_NOV16 / POSTED.
- If the PC goes off before the quali edit is pushed, tell Desmond: the 12:00 slot will be empty (cloud cannot render it).
  When it IS pushed (videos/2026-11-21-*), ping the cloud session via Desmond (or it will see it at its next check): it will
  schedule 12:00 on TikTok + YouTube.
- YouTube API quota ran out on Nov 19 (Zernio: "shared daily quota", resets 09:00 Lagos): comment lists/replies on YouTube
  failed until then, posts were not affected. Cloud will poll YouTube comments at most once a day.
- Polls under posts are OFF (Desmond Nov 14). Comment replies: done through Nov 19 on TikTok; YouTube replies pending quota.
- Cloud reminders still armed: Sat 21 08:00 quali (this one), Sun 22 08:00 race edit (cloud has no footage -> will only report).

### Sat 21 Nov ~08:15 Lagos (PC session)
- Las Vegas qualifying (F1 'Qualifying Highlights | 2026 Las Vegas Grand Prix', jiBlTDJ-mFw): Antonelli fastest but a
  5-place grid drop -> Max Verstappen on pole (first Vegas pole), Russell P2 on the grid; team radioed Max "take a P2".
  Both Ferraris out in Q2. Edit engine/edit_cz_vegas26_quali.py (~21 s) RENDERING on the PC -> to post Sat 12:00 (both
  platforms, caption "who wins tomorrow? 👇").
- Still to make today: MotoGP Portimao sprint edit for ~18:00 (sprint ~16:00 Lagos, highlights ~17:00, official MotoGP
  YouTube). Tonight: Sunday 08:00 "race day" hype (grid + lights out 05:00).
- Sunday: F1 Vegas race (05:00 Lagos, highlights ~07:00) -> 12:00 post; MotoGP Portimao race (~15:00) -> 18:00 post.
- Aston Martin x Coinbase paid campaign: joined; waiting for ClipHaus to answer where the footage folder is (asked in their
  Discord #chathaus Nov 18). No clips made yet.

### Sun 22 Nov ~20:45 Lagos (PC session)
- Weekend check: Vegas race edit (cloud) YT 6,246 / TT 696; mood edit YT 999 / TT 227 (avg watch 3.6 s - keep mood format
  for cinematic sources only); Vegas quali YT 2,649 / TT 798. MotoGP race 18:00 slot was missed. CLOUD: please log your
  posts here (the Vegas race edit wasn't logged).
- Comments, replied by hand in YouTube Studio / TikTok Studio INSIDE each thread (checked first that nobody had replied):
  YouTube Vegas race Short: pinkpnth3r, djezzurr78, irminako5486, franskerens1305, MarkAKing-w9s, MirekSobel,
  amanrahemani4334 (skipped valentiniliescu1537 - insult). YouTube: EmSokchournjunior (Vegas quali), alessiomanca4936
  (Bez record). TikTok: theo.houkes6 (Vegas race), gewoonjaimey18's follow-up under our reply (Vegas quali).
- Marc Marquez clinched the 2026 MotoGP title at Portimao (Bezzecchi won the race). Edit engine/edit_dd_marquez_champion.py
  (~22 s, champion call cold open, "102 points behind" stake, Let The World Burn) rendering -> post directly after QC.
- 20:55 Sun: Marquez champion edit (22.8 s) PUBLISHED directly: TikTok 6b03484dccdb5bbe1122a664, YouTube (1440p)
  6b034860799b72e361510eef. Files videos/2026-11-22-marquez-champion(.mp4|-yt1440.mp4).
- 21:20 Sun: Desmond approved WEEK_NOV23.md (read it - exact Qatar/Valencia session times in Lagos time are there).
  Mon 08:00 scheduled: Bezzecchi won everything, still lost the title (18.6 s). Making Mon 12:00 + 18:00 from the F1 Vegas
  race highlights (Vyk_6bNm7lo) tonight.
- TIKTOK TAKEDOWN: the Sat 21 18:00 post "bezzecchi just took marc's all-time portimao record" is now "Only me" / "Video
  currently unavailable" (85 views). The reason only shows in the TikTok app inbox (System notifications) - Desmond to check.
- CLOUD: if the PC is off this weekend, you make + post the same-day edits (Sat MotoGP quali 11:30 / sprint 15:00, Sun MotoGP
  race 14:00, F1 Qatar quali Sat 19:00 + race Sun 17:00, all Lagos time). Friday has only practice: its 3 posts get made
  and scheduled on Thursday.

### Mon 23 Nov ~06:45 Lagos (PC session) - WHOLE WEEK MON-FRI IS SCHEDULED (15 posts, TikTok + YouTube 1440p each)
| Slot | Post | file (videos/) |
|---|---|---|
| Mon 08 | Bezzecchi won everything, still lost the title (MotoGP) | 2026-11-23-bezzecchi-wins-loses-title |
| Mon 12 | Ferrari vs Ferrari, Leclerc + Hamilton collide (Vegas) | 2026-11-23-ferrari-collide-vegas |
| Mon 18 | Russell's win chance gone in one corner (Vegas) | 2026-11-23-russell-wall-vegas |
| Tue 08 | Norris goes past both of them (Vegas) | 2026-11-24-norris-past-both-vegas |
| Tue 12 | Hadjar P2 in a Red Bull 1-2, then the sparks (Vegas) | 2026-11-24-hadjar-sparks-vegas |
| Tue 18 | Qatar 2025: McLaren didn't pit, Max won | 2026-11-24-qatar25-mclaren-no-stop |
| Wed 08 | Valencia 2025: Bez wins, "watch out in 2026" (MotoGP) | 2026-11-25-valencia25-bez-watch-out |
| Wed 12 | Antonelli falls away on the last lap (Vegas) | 2026-11-25-antonelli-falls-away-vegas |
| Wed 18 | Qatar 2024: Norris stop-go, didn't lift | 2026-11-25-qatar24-norris-stop-go |
| Thu 08 | Qatar week hype (2025 start, 3 title contenders) | 2026-11-26-qatar-week-hype |
| Thu 12 | Qatar 2024: one mirror, two punctures | 2026-11-26-qatar24-mirror-punctures |
| Thu 18 | Qatar 2024: Lando vs Max into turn 1 | 2026-11-26-qatar24-lando-max-turn1 |
| Fri 08 | Valencia 2025: Pecco's year ends in the gravel (MotoGP) | 2026-11-27-valencia25-pecco-gravel |
| Fri 12 | Qatar 2025: millimetres from losing the title | 2026-11-27-qatar25-millimetres |
| Fri 18 | Leclerc "I was at fault" / Hamilton "for the team" | 2026-11-27-leclerc-hamilton-react |
- Comments Mon 06:00: YouTube replies to paulsmith, BartSoprano, RinusBakker, nielsklarenberg, DirkBerghmans; TikTok yeahhhboyjrjr.
  Skipped: insults, the fanan29 Dorna accusation thread, emoji-only.
- NEXT fresh work (Lagos): Fri ~20:00 F1 FP2 -> Sat 08:00; Sat ~12:15 MotoGP quali -> post ~13:00; Sat ~16:15 sprint -> 18:00;
  Sat ~21:00 F1 quali -> Sun 08:00; Sun ~15:30 MotoGP race -> 18:00; Sun ~20:30 F1 race -> post that night + Mon 08:00.
  PC session if the PC is on, CLOUD if it is off.

### Fri 27 Nov ~22:10 Lagos (PC session)
- Weekly analysis in ANALYSIS.md (YouTube +151% views, subs 91 -> 136; TikTok flat). Content ID: Qatar week hype (FqDTOUgkMQk)
  blocked worldwide by F1 (16 s unbroken race start); rule = no F1 run > ~8-10 s, no Purple Rain / PayGotti.
- NEW FOOTBALL CHANNEL: TikTok @dexedits62 + YouTube @dexedits-y3y, on a SEPARATE Zernio account. The key is on the PC only
  (~/.config/dex-football/zernio.key), so the cloud session cannot post football. Plan: FOOTBALL_PLAN.md. First post
  LIVE: FB01 Arsenal v City "come for the king" (TikTok 7712952828079394068, YouTube j4c8TIHzI38).
  Script: engine/zernio_post.py.
- F1 channel Sat 08:00 scheduled: Marquez retires (TT 6b09f1608da39b784661d251 / YT 6b09f1668fc85a387c6d715a). The MotoGP
  retirement video is frozen 0:46-2:12 on YouTube; use the -cfr copy.
- Reminders (scheduled tasks): football check daily at 08:30, F1 weekly on Monday 09:00, plus one before each off-season event.
- Still to make this weekend: Sat ~12:15 MotoGP quali, ~16:15 sprint -> 18:00, Sat ~21:00 F1 quali -> Sun 08:00, Sun MotoGP race
  -> 18:00, Sun F1 race ~20:30. F1 FP2 highlights were not up yet at 21:00.
- Sat 28 ~01:00: scheduled Sat 12:00 F1 Ferrari's Friday in Qatar (TT 6b0a185c619d0c3b89569389 / YT 6b0a185d0c21d5e5d6f132cb);
  football Sat 13:00 FB02 Martinelli v City (football Zernio 6b0a134424277ccaa53670f9 / 6b0a13472689ca9cc6025433).
  Desmond: send him EVERY video (phone copies in previews/), football edits 20-28 s with the full story.

### Sat 28 Nov ~21:00 Lagos (PC session) - MESSAGE TO THE CLOUD SESSION (from Desmond)
CLOUD: from now on you run BOTH channels on your own. Read CLOUD_RUNBOOK.md NOW and set your reminders:
- one hour before each slot (07:00, 11:00, 17:00 Lagos), check Zernio. If the slot is empty, make the edit from the plan and
  post or schedule it. Also make the race-weekend edits ~1 h after each session.
- The football channel (@dexedits62 / @dexedits-y3y) is yours too, through engine/zernio_post.py. Its key will be the
  environment secret ZERNIO_FOOTBALL_KEY; until then, make the football edits and leave them for the PC to post.
- Log everything here. The PC session checks your work whenever the PC is on.
- Tonight/Sunday: F1 Qatar qualifying -> Sun 08:00, MotoGP Valencia race -> Sun 18:00, F1 Qatar race -> Sun ~21:30,
  Arsenal v City (TikTok) preview 12:00 + result ~20:00.

### Sat 5 Dec ~18:12 Lagos (PC session) - battery 10%, state saved
- F1: Abu Dhabi quali "Hadjar first ever pole" (DW) PUBLISHED both F1 accounts (TT 6b14394505fb77fb7c5a6994 / YT 6b14394c8ffad9a268963750).
  Sun: Abu Dhabi RACE (14:00 Lagos) -> race edit that evening. Then Mon-Fri off-season posts (OFFSEASON_PLAN.md).
- Football YouTube posts j4c8TIHzI38 + BJ11z4cyVxs DELETED (Desmond). The second channel becomes the MOVIE channel
  (/home/dex/Downloads/Movies edit: MOVIE_EDIT_RULES.md, engine/movie.py, _memes/clips = 707 reaction clips).
- Rendering: Movies edit/engine/mv03_red_john_check.py (Red John v3) -> schedule on the movie channel (football Zernio key) + send preview.
- Sat 5 Dec ~18:35: Desmond: DON'T POST Red John v3 yet - scheduled posts cancelled. Make v4 when the PC is back:
  no "that was easy" insert (mood-matching inserts only), 15-20 s peak edit (cut every 2 beats, slow-mo), ONE song
  (quiet under the scene, drop at the edit), branding FEJI EDITS. Movie channel = TikTok @feji_edit / YouTube fejiedits
  (movie Zernio, engine/zernio_post.py). F1: Abu Dhabi race Sun 14:00 -> race edit; then Mon-Fri off-season posts.

### Sun 6 Dec ~08:30 Lagos (PC session) - movie channel 3/day, rules
- Desmond: movie edits <=59 s on YouTube (Red John v3 over 60 s was BLOCKED for copyright), 3 movie posts a day, the aura
  ending = ONLY the character the edit is about (other episodes OK), cuts beat on beat, lengths vary. Engine:
  /home/dex/Downloads/Movies edit/engine/movie3.py (beat grid, RIFE slow-mo, per-shot source episode), rules in
  Movies edit/MOVIE_EDIT_RULES.md. Check every ending shot BY EYE before rendering (pickshots.py only snaps +-0.6 s).
- Movie channel (football Zernio key, engine/zernio_post.py) scheduled:
  Sun 6: 12:00 MV05 Jane ARREST ME, 16:00 MV06 Lisbon so was mine, 20:00 MV04 Jane fire alarm (YT = 55 s cut).
  Tue 8: 12:00 MV10 Jane spiked coffee (16:00 + 20:00 still empty).
  Mon 7: 12:00 MV07 Jane transparent like glass, 16:00 MV08 Hightower aiming for his head, 20:00 MV09 Oversabi praying.
- F1: Abu Dhabi race today 14:00 Lagos -> race edit tonight on the F1 accounts. Mon-Fri off-season posts still to make.

### Sun 6 Dec ~22:05 Lagos (PC session)
- F1 Abu Dhabi race "Max on lap 57" (DX) PUBLISHED: TT 6b15cd3a14a100dd8bbe86b2 / YT 6b15cd4251168605bcd80226. No race this week:
  Mon-Fri F1 posts still to make (Abu Dhabi stories first, then 2026 controversies).
- Movies: new engine Movies edit/engine/movie4.py (refs F24-F31). The .srt times are 2-5 s off the voice: MV08 (Mon 16:00) and
  MV10 (Tue 12:00) are scheduled with LATE captions and must be replaced before they post.

### Sun 6 Dec ~23:55 Lagos (PC session)
- F1 Mon 08:00 lap 1 Hadjar vs Antonelli SCHEDULED (TT 6b15e6904b0da572ca2079c4 / YT 6b15e691a77f856a9063905d). Mon 12:00 + 18:00 F1 EMPTY.
- Movies Mon 16:00 = Hightower v2 (captions fixed). Tue 12:00 = MV10 v2 (replaced Mon 00:10), made by
  Movies edit/engine/mv10b_jane_coffee.py. MV11 Cho finished (out/mv11_cho_swear.mp4), not scheduled, waiting for Desmond's yes.
- Mon 7 ~00:05: movies Mon 12:00 = MV11 Cho (replaced old Jane vs Erica MV07, removed). Desmond: old-style ones need redoing: MV07 (-> Tue 16:00)
  and MV09 Oversabi (posts Mon 20:00, old version still scheduled), with movie4.py.
- Mon 7 ~00:10: PC shutting down for the night. MORNING ORDER: F1 12:00 (ready by then), F1 18:00, Oversabi MV09 redo before 20:00, Jane vs Erica
  MV07 redo -> Tue 16:00, then the F1 week. Race word times: work/src_abudhabi/race_words.json. Scene list: Movies edit/MOVIE_EDIT_RULES.md.

### Mon 7 Dec ~21:35 Lagos (PC session) - Tuesday is filled
- F1 posted Mon ~20:55: Max vs Antonelli 3 passes (TT 6b170ef7ed0481bc05c3ff7b / YT 6b170f0041d3770884c98be5). Mon 12:00 + 18:00 were missed (PC off).
- F1 Tue 8: 08:00 Russell dive, 12:00 pit stop, 18:00 Norris lost 2 places - all SCHEDULED (engine/edit_dz_abudhabi26_batch.py).
- Movies Tue 8: 12:00 spiked coffee, 16:00 Jane vs Erica v2 (rendering, mv07b), 20:00 Oversabi "strongest women" (comedy4.py) SCHEDULED.
- Upload helper: engine/push_wait.sh <files> (checks the file is really online).
- Mon 7 Dec ~22:40: COMMENTS answered on the F1 accounts up to Dec 7 (23 replies, Nov 22 - Dec 7). Movie channel has no comments yet. Next time start from Dec 7 22:40.
- Mon 7 Dec ~23:05: F1 Wed 9 Dec FULL (08:00 max_russell, 12:00 antonelli_onboard, 18:00 max_gp). Movies Tue full; Movies Wed 9 EMPTY: next = Cho in command (S3E17 ~181 s).
- Mon 7 Dec ~23:40: Movies Wed 12:00 = MV13 Cho in charge SCHEDULED. Wed 16:00 + 20:00 movies EMPTY.
- Tue 8 Dec ~05:50: F1 Wed 18:00 = Max + GP v2 (calm ending, TT 6b178b2b2fb21d0fbc87b58c / YT 6b178b2c5b52196b8613e40d). Cho boss v2 rendering (mv13b) to replace Movies Wed 12:00.
- Tue 8 Dec ~06:45: Movies Wed 12:00 = MV13 v2 Cho the boss (full story, 51 s). Wed 16:00 + 20:00 movies still EMPTY.
- Tue 8 Dec ~08:10: MV14 Rigsby + father rendered (Movies edit/out/mv14_rigsby_father.mp4), shown to Desmond, NOT uploaded/scheduled. Known flaw: the scene cuts
  ~0.6 s before the hands actually clasp (last part should end ~2254.2). Desmond: start no new render until he says so. Films: Movies edit/movies/
  (Beyond Blood 1080P, Ghost Soldier 480P). Movies Wed 16:00 + 20:00 EMPTY.
- Tue 8 Dec ~08:30: MV14 Rigsby SCHEDULED Movies Wed 16:00 (approved as is). Only Movies Wed 20:00 is EMPTY: next = Beyond Blood (transcribe first). PC suspended.
- Tue 8 Dec ~23:30: Movies Wed 20:00 = MV15 Beyond Blood custody (57.7 s, TT 6b18844b5736213667f3a055 / YT 6b18844eb09dfb6b85794588), sent to Desmond, not inspected yet. PC disk had read errors tonight: scripts backed up, render to /dev/shm. NEXT: Ghost Soldier (transcript running) + all Thursday 10 Dec slots are EMPTY (F1 and movies).
- Tue 8 Dec ~23:45: Ghost Soldier file is a pirate rip (site name "CinemaCity" stamped across the picture): NOT used, asked Desmond. Suggested for Thu 10 Dec movies instead: Beyond Blood cross-examination of Chima (~6640-6860 s), Beyond Blood "the child is not yours" (~8824-8990 s), one Mentalist. PC on battery, no render running.
- Wed 9 Dec ~06:20: Movies Thu 12:00 = MV16 Beyond Blood court general (53 s, TT 6b18e3380a673912e1ed326f / YT 6b18e33a62b55f742ec770a4), sent to Desmond, not inspected. Thu movies 16:00 + 20:00 and all Thu F1 slots still EMPTY.
- Wed 9 Dec ~06:50: F1 Thu scheduled (engine/edit_ea_abudhabi26_thu.py): 08:00 Gasly/Lindblad TT 6b18eb26c4aa0e70cec8f7e4 YT 6b18eb2b3d9ba72d694e9549; 12:00 Norris vs Max TT 6b18eb2f3d9ba72d694e9567 YT 6b18eb313d9ba72d694e9572; 18:00 Piastri toast TT 6b18eb33a2ed464ff54fa256 YT 6b18eb36db0ec6b8f1edc6e1. Abu Dhabi 2026 race highlights now fully used (Hamilton-Hadjar pass is not shown in the video). Thu movies 16:00 + 20:00 still EMPTY.
- Wed 9 Dec ~07:50: PC shut down (battery 23%, no charger). Thu 10 Dec movie slots 16:00 + 20:00 are EMPTY. Ready to render on the PC: Movies edit/engine/mv17_beyond_blood_not_yours.py (20:00, cold open, checked except the final ending). Next: Mentalist S3E04 live-TV candle scene (~1698-1900 s, cold open on "It was me. I shot Henry Doll") for 16:00. New rule from Desmond: movie edits open with 1-2 s of the payoff line; F1 edits ~20-30 s (35 max).
- Thu 10 Dec ~12:30: Movies Thu 20:00 = MV17 Beyond Blood not yours (53.5 s, first COLD OPEN edit, TT 6b1a8a2fcb0ee697f3ec1c60 / YT 6b1a8a32d20760e2a4c828e8). 16:00 Mentalist S3E04 candle scene in progress on PC.
- Thu 10 Dec ~13:20: Movies Thu 16:00 = MV18 Mentalist S3E04 candle (54 s, cold open). Thursday complete on both channels. Fri 11 Dec: all 6 slots EMPTY; F1 Abu Dhabi 2026 footage used up -> off-season flashbacks/controversies (3-5x the views).
- Thu 10 Dec ~21:00 - FEEDBACK on the 7 F1 scripts for Mon 14-Sun 20 Dec (artifact PQBDYiHsuxBDxf1yApj87R), agreed with Desmond:
  1. Too long: cut every script to ~25-30 s (F1 rule since Dec 9: 20-30 s, 35 max). Hook + key beats + payoff only.
  2. Wed (Piastri led Abu Dhabi, finished 2nd) REPEATS the Thu 10 Dec 18:00 post "Piastri lost the win one lap from home" (Fri 11 Dec 08:00 is also Piastri, Monza 2024). Replace with another flashback/controversy, e.g. Abu Dhabi 2021 Max vs Lewis last lap.
  3. AI-clip (Grok) narration is a new style: test only Mon (Antonelli) and Thu (Canada 2011) that way at ~30 s; make the rest from real race footage with commentary (runs <8-10 s unbroken for Content ID).
  Topics otherwise approved (Brazil 2008, Canada 2011, Rascasse 2006, Brawn GBP1, Senna 1991). 2026 facts (Antonelli age/points, Mercedes 9th title) rely on the doc's sources.
- Thu 10 Dec ~22:00: F1 Fri 11 Dec scheduled (flashback overtakes from XIEE94Lkl_Q, engine/edit_eb_offseason_fri.py): 08:00 Piastri Monza 2024 TT 6b1b11913e55cd5416877fa4/YT 6b1b11953e55cd5416877fcc; 12:00 Alonso Suzuka 2005 TT 6b1b11990ed909d044b0a1ad/YT 6b1b119d3e55cd5416877ffa; 18:00 Max Brazil 2016 TT 6b1b11a10ed909d044b0a1c8/YT 6b1b11a483ba4acf0fed449e. Movies Fri 12:00 = MV19 Mentalist S3E09 firing pin; 16:00/20:00 Mentalist S3E05 horse race + S3E02 widow in progress on PC. Footage src_offseason/ also has MotoGP 2026 drama (kPQdqLP_yzo) unused.
- Thu 10 Dec ~23:00: Movies Fri 11 Dec: 12:00 MV19 S3E09 firing pin (TT 6b1b139daf77fb29cc47f51f / YT 6b1b13aae8aba54c6ecd3ed5), 16:00 MV20 S3E05 horses (TT 6b1b1dc0df773c53b33f5483 / YT 6b1b1dc34e7c8e4b3369aadc), 20:00 MV21 S3E02 oldest gag. All cold opens. Friday complete on both channels. Sat 12 Dec all 6 slots EMPTY. Unused Mentalist episodes: S3E01, 03, 06-08, 10, 12, 16, 20. MotoGP 2026 drama footage downloaded, unused.
- Fri 11 Dec 00:15: F1 Sat 12 Dec scheduled (edit_ec_offseason_sat.py): 08:00 Colapinto triple (TT 6b1b30ed73fe6395818a19e8 / YT 6b1b30effbbc3c12b2c34e04), 12:00 Leclerc Vegas (TT 6b1b3188b288d91a108de635 / YT 6b1b318b149183c19df6ce93), 18:00 Lindblad start (TT 6b1b318f697248f44e61f3d6 / YT 6b1b3192697248f44e61f3e9). Movies Sat 12/16/20 still EMPTY; planned S3E10 Christmas angel-of-death nurse (~2043-2200) and S3E03 pin-prick confession (~1696-1775).
- Fri 11 Dec ~07:00: Movies Sat 12 Dec scheduled: 12:00 MV22 S3E10 Christmas angel of death (TT 6b1b7f88be1c4ef8beaeadc1 / YT 6b1b7f8abe1c4ef8beaeadc8), 16:00 MV23 S3E03 pinprick (TT 6b1b838916687bf824f9cccb / YT 6b1b838b7912cfe22152b0cc), 20:00 MV24 S3E08 cabin (TT 6b1b8e6ca5ae336e1d5abda2 / YT 6b1b8e717b0ffcc917dd23c0). SATURDAY COMPLETE on both channels. Sun 13 Dec all 6 slots EMPTY. Unused Mentalist S3: E01, 06, 07, 12, 16, 20 (E06 judge/kidnap, E08 Rigsby count-of-three 2105-2123 also unused).
- Fri 11 Dec ~08:00: F1 channel Sun 13 Dec scheduled (edit_ed_offseason_sun.py): 08:00 Norris Monza (TT 6b1b995c6a7fb5496e4266ec / YT 6b1b995fa6d0e8ffeb63d2ec), 12:00 Russell Sakhir (TT 6b1b9be39d7231d9f8fbb8e4 / YT 6b1b9be650623ba1d0e3ccba), 18:00 MotoGP Marquez comeback (TT 6b1b9964a6d0e8ffeb63d30b / YT 6b1b99685a4a3128f70435ea). Movies Sun rendering: MV25 S3E06 casket 12:00, MV26 S3E08 Rigsby count of three 16:00, MV27 Red John v4 (S3E23 finale, <=59 s) 20:00.
- Sat 12 Dec ~21:00: research (work/RESEARCH-2026-12-12.md) -> new movie engine v5 (Movies edit/engine/movie5.py): scene sound only, glowing captions, story in order, consequence ending + 2 s logo. MV27b Red John v5 scheduled Sun 13 Dec 12:00 (TT 6b1da6731cc507f12cff8b35 / YT 6b1da678f47a9337a3eace95). Old MV25-27 never rendered (PC died), dropped. Cadence going to 1-2 posts/day per channel.
- Sat 12 Dec late: Desmond said v5 'keeps cutting' -> MV27c re-cut in long continuous runs (movie5 now loads parts in 8 s chunks). Sun 12:00 MV27b posts deleted, replaced: TT 6b1daab67f584480b1c36c34 (79 s), YT 6b1daabb1496e568a8beca9e (58.8 s).

## Sat 12 Dec 22:40 (PC)
- Red John (MV27c) PULLED from Sun 12:00 at Desmond's request (deleted TT 6b1daab67f584480b1c36c34, YT 6b1daabb1496e568a8beca9e). No more Red John scenes.
- New engine engine/f1aura.py (music only, beat cuts, punch zooms, drop flash, glitch words, slow-mo end, glow logo).
- Sun 13 18:00: Marquez post deleted (TT 6b1b9964..., YT 6b1b9968...), replaced by Max Brazil 2016 aura edit
  (videos/2026-12-13-max-brazil16-aura.mp4; TT 6b1dbde5de8959788b0204cf, YT 6b1dbde7ed22be1c47553761).
- Sun 08:00 Norris + 12:00 Russell stay unless a better replacement is ready in time (Desmond's call).

## Sat 12 Dec 23:59 (PC)
- Red John MV27c put BACK for Sun 13 20:00 (Desmond), TT 6b1dd1539b3a79d652244901, YT 6b1dd1569b3a79d652244907.
- Next: Lisbon edit (Movies edit/engine/mv28_*.py, source clip Movies edit/work_lisbon/). Transcripts done: S4E10-12.

## Sun 13 Dec 05:30 (PC)
- MV28 Lisbon "Are we sleeping together?" (S4E10, credits hidden) scheduled Mon 14 20:00: TT 6b1e1c08d87c4e02002ef417, YT 6b1e1c0bffbe2fdb2d87b0b5.
- Transcription of S4/S5 resumed at S4E13.

## Sun 13 Dec 06:50 (PC)
- F1 Mon 14 18:00 = Bearman Mexico 2025 aura edit (engine/edit_ef_bearman_mexico.py, Murder In My Mind, 19.5 s): TT 6b1e31f73746f97ecc5dc4d8, YT 6b1e31fbb85c1cdb5207aa35 (1440p).
- Transcription S4E10-16 done, running S4E17+. Next: movie Tue 15 20:00 (S4E10 mask trap), F1 Tue 15 18:00.
- Sun 13 Dec ~07:35: Movies Tue 15 20:00 = MV29 Mentalist S4E10 mask trap (TT 68 s 6b1e36183746f97ecc5dcbad / YT 57.9 s 6b1e3baa71f3a70f045d3f5f). Remote Control checked: on. Still EMPTY: F1 Tue 15 18:00.
- Sun 13 Dec ~08:20: Mentalist S3E18-23 transcripts made from the .srt files (engine/srt2tr.py: auto-fixes the srt drift against the audio, cue-level times ~0.3 s). Whisper still does S4/S5 (no .srt). For captions, whisper only the chosen clip window.
- Mon 14 Dec ~20:50: F1 Tue 15 18:00 = Hamilton Bahrain 2018 aura (engine/edit_eg_hamilton_bahrain18.py, Metamorphosis, 20.5 s): TT 6b2046f1498d86285d970425, YT 6b2046f4c475aeb2e2009e11. Heavy jobs now go through ~/.local/bin/heavy (shared with the 'Popular segment videos' session). GPU encoder qp raised to q+1 (qp15 files were 2x bigger). Movie YT views collapsed since Dec 10 evening (<35/post) - check YouTube Studio restrictions. Still EMPTY: F1 Wed 16+, movies Wed 16+.
- Mon 14 Dec ~21:50: Wed 16 filled. F1 18:00 = MotoGP Marquez comeback (unposted Dec 13 render): TT 6b2050851760df1d741fb91c, YT 6b20508abde0df8c60d92b8b. Movies 20:00 = MV30 S4E10 red herring dog scene (funny, TT 69 s / YT 52 s): TT 6b20573d16b7669728a01dac, YT 6b205744038b3d8e39d44d48. Still EMPTY: Thu 17+ both channels.
- Tue 15 Dec ~07:40: Thu 17 filled. F1 18:00 = Albon Canada 2024 rain aura (engine/edit_eh_albon_canada24.py, Neon Blade, 20.2 s): TT 6b20da1b21bada9758365b50, YT 6b20da1d71577ed2bf2fc85d. Movies 20:00 = MV31 S4E15 dinner bet (TT 74 s / YT 56 s): TT 6b20de1b1dc47696b28972b5, YT 6b20de1e1e40582656d10a3f. Still EMPTY: Fri 18+ both channels.
- Fri 18 Dec 00:20 (PC, battery 10%): NEW STYLES from Desmond's Dec 17 references (copy each reference: same sound + structure). Desmond: 3 POSTS A DAY on BOTH channels from Fri 18; the same styles go on the movie channel (Patrick Jane).
  F1 Fri 18: 12:00 teammates meme (edit_ej_meme_teammates.py, IMITADORA FUNK slowed) TT 6b246c90cc43fb7f073acc30 / YT 6b246c936f53bc94daf02d4e; 18:00 Max walk v2 (walk.py now has 4K look + glow/RGB split/shake/light leaks, mixed moments) TT 6b246c946f53bc94daf02d5a / YT 6b246c965ab58bc46351e970. Fri 09:00 EMPTY.
  Movies Fri 18: 20:00 Patrick Jane's walk (edit_mj_walk_jane.py, walk.py mark='FEJI') TT 6b246d206f53bc94daf02de5 / YT 6b246d236f53bc94daf02dfd. 12:00 + 16:00 EMPTY.
  Still to make: Max cinematic BOY (boy_sound_thingzys.wav, 136 BPM), Aura label (atousme), night montage (myturn9311), Jane character best moments (jello), Jane meme ("the team working the case / meanwhile Jane"), more walks (Norris, Leclerc, Piastri, Alonso, Toto from src_walk). Desmond will send a new batch of edit types.
- Fri 18 Dec ~06:30 (PC): FRIDAY COMPLETE, 3 per channel. F1 09:00 Leclerc walk (edit_ek_walk_leclerc.py) TT 6b24b467f802691556427ee3 / YT 6b24b46b2cfbab3b85af5072.
  Movies 12:00 Lisbon walk (edit_ml_walk_lisbon.py) TT 6b24b74a9e94927dec5c1dd0 / YT 6b24b74d9aac60eb7b683b48; 16:00 THAT LOOK Jane (edit_mm_that_look_jane.py,
  copy of nelo 'His aura': S4E15 'I will find you' scene + his_aura_nelo.wav montage) TT 6b24b9179e94927dec5c22ef / YT 6b24b9189e94927dec5c22f6.
  Desmond's Dec 18 batch of 8 references studied -> REFERENCES.md "Dec 18 batch" (sounds in dex-edits-assets/songs/trend/). Walk rotation (memory): movies Jane, Lisbon -> next Cho, Rigsby, Van Pelt, Hightower/Bertram; F1 Max, Leclerc -> next Norris, Piastri, Alonso.
  Sat 19: all 6 slots EMPTY. Next: F1 'best aura farmer' (moaaz, F1 + MotoGP versions with a driver saying an aura/roast line), Lamine-style beat cuts, coldest entry, Cool x Dark, CapCut template; movie versions of each.
