# CLOUD RUNBOOK - what the cloud session ("Video editing capabilities") does on its own (Desmond, Nov 28 2026)

Desmond is often away (early mornings around 5-6 am he is usually not available) and the PC is off a lot. So the CLOUD
session runs both channels by itself, without waiting for him, and the PC session checks your work whenever the PC is on.
Read this, CLAUDE.md, EDITING_RULES.md, ANALYSIS.md, FOOTBALL_PLAN.md, WEEK_NOV23.md and the end of HANDOFF.md first.

## 0. NEW RULES FROM SUN 13 DEC 2026 (Desmond) - these override everything below
- QUALITY OVER QUANTITY. At most ONE post a day per channel: F1 channel 18:00, movie channel 20:00 (Lagos). Empty slots are fine.
  Do NOT fill slots with filler; the old "never leave a slot empty" rule is cancelled.
- Every edit must pass the VIRAL CHECK before it is scheduled: watch it second by second and ask "if @f1edits.ae / @red_aeditz /
  @grain.aep posted this exact video, would it blow up like their hits?" (see work/RESEARCH-2026-12-12.md in the PC notes).
  If not: don't post it. Write the honest verdict in HANDOFF.md.
- Movies: The Mentalist only, fresh scenes (Seasons 4-5 first), never a scene already posted; mix crime, genius, FUNNY and HAPPY
  moments. Scene sound, main lines only, short pieces, full ending.
- F1: tie to what people are talking about this week, or a trend; emotion and effects (tracking circle, reaction, glitch word).

## 1. Set your own reminders NOW (one per slot, all times Africa/Lagos = UTC+1)
Every day, ONE HOUR BEFORE each slot, run a check:
| Check at | For slot | Channel |
|---|---|---|
| 07:00 | 08:00 | F1 channel + football |
| 11:00 | 12:00 | F1 channel + football |
| 17:00 | 18:00 | F1 channel + football |
| race weekends: ~1 h after each session ends (see section 3) | fresh race edit, post directly | F1 channel |
| big football evening: ~1.5 h after full time | result moment | football (TikTok) |

## 2. What each check does
1. Look in Zernio for anything already scheduled or published for that slot:
   - F1 channel: Zernio connector (TikTok dex_edit0 = 6aea02e372766ee660c00d1b, YouTube dexedits-z3p =
     6aea02c8e64468f4036068d9), posts_list.
   - Football: `python3 engine/zernio_post.py list` (TikTok @dexedits62 / YouTube @dexedits-y3y). It needs the football
     key - see section 5.
2. If the slot is already filled: do nothing, write one line in HANDOFF.md.
3. If it is EMPTY: follow the plan (section 3), get the source, make the edit (engine/master.py, rules below), check the
   frames + audio, push the video to videos/, post or schedule it for the slot, and log it in HANDOFF.md (time, post ids,
   file). Never leave a slot empty.
4. Never post the same slot twice: the PC session also posts. Always check Zernio first.

## 3. This week's plan (Nov 29 - Dec 6)
F1 channel (3 posts a day, 08:00 / 12:00 / 18:00):
| Day | 08:00 | 12:00 | 18:00 |
|---|---|---|---|
| Sun 29 | F1 Qatar qualifying (Sat 19:00 session) | Marquez's last race build-up | MotoGP Valencia RACE (race 14:00, highlights ~15:30) |
| Sun 29 night | F1 QATAR RACE (race 17:00-19:00, highlights ~20:30): post directly ~21:30 | | |
| Mon 30 | Qatar race - 2nd story (controversy / "whose fault? 👇") | Marquez's final race / farewell | Qatar race - strongest moment or radio |
| Tue 1 - Thu 3 | Abu Dhabi build-up: Abu Dhabi flashbacks (2021 last lap is THE story, use short runs), title-fight state | MotoGP 2026 season best moments (controversy first) | best Qatar/Abu Dhabi controversy "whose fault? 👇" |
| Fri 4 | Abu Dhabi week hype | F1 FP1/FP2 moment (FP1 ~13:30, FP2 ~17:00 Lagos - check formula1.com timetable) | FP2 story |
| Sat 5 | FP2/FP3 story | qualifying build-up | F1 Abu Dhabi QUALIFYING (check time) - post directly |
| Sun 6 | quali story | race-day hype | F1 ABU DHABI RACE (season finale) - post directly after highlights |
From Dec 7: OFFSEASON_PLAN.md (top-10 countdowns, "most controversial moment of 2026", Formula E Dec 18-19, Dakar in Jan).

Football channel (DAILY, every day of the week - football always has matches):
- 08:00 / 12:00 / 18:00 like F1, plus a result post ~1.5 h after a big evening match. Big evening match = a PRE-MATCH clip a few
  hours before ("how will this go? 👇") and the result moment after.
- Sun 29: Arsenal vs Man City 17:30 (preview 12:00, result ~20:00), Everton vs Liverpool 13:00, Barcelona 16:15.
- Midweek: Champions League / cup nights. Research each morning (web search) what is on today and what happened yesterday.

## 4. Sources (YouTube downloads are blocked in the cloud - use these)
- F1: formula1.com video pages -> Brightcove player (yt-dlp on
  players.brightcove.net/6057949432001/default_default/index.html?videoId=<id>), 720p: show it as a DOWNSCALED band, never
  upscale >1.4x (EDITING_RULES).
- MotoGP: motogp.com videos, or the official @motogp TikTok (single TikTok videos work with yt-dlp).
- Football: official TikTok accounts (yt-dlp on single TikTok video URLs): @premierleague, @laliga, @seriea, @bundesliga,
  @championsleague, club accounts (@arsenal, @mancity, @liverpoolfc, @realmadrid, @fcbarcelona...). Also the club and league
  websites. Download in 1080p when offered.

## 5. Football key (Desmond adds it - never write it in this repo, this repo is PUBLIC)
The football posting key must reach you as an ENVIRONMENT SECRET named ZERNIO_FOOTBALL_KEY (set by Desmond in the cloud
environment settings, like the Gemini key) - engine/zernio_post.py reads it from there. If it is missing, still make the
football edits, push them to videos/, and write in HANDOFF.md "football ready, not posted: key missing" so the PC posts them.

## 6. Rules that cost us views (read ANALYSIS.md)
- F1 edits ~20-30 s is normal (35 max, Desmond Dec 9: "increase it"), full story + reaction; FOOTBALL 20-28 s with the FULL story (set-up, build-up, moment, reaction) - never cut a sentence.
- Content ID: no single continuous run of F1/MotoGP/league footage longer than ~8 s; never the race start as one long piece.
- FOOTBALL: Premier League match footage gets BLOCKED on YouTube (FA Premier League claim) -> PL match moments go to TikTok
  only; YouTube football = other leagues, pressers, interviews, training, club-made content.
- No Purple Rain, no PayGotti songs (region-blocked).
- Caption = hook + question + 👇, then the CTA ("an F1 edit every day" only on F1 posts, "a race edit every day" on other
  motorsport, "a football edit every day ⚽" on football).
- Cold open on the payoff. YouTube gets the 1440p file, TikTok the normal file.
- Log EVERYTHING in HANDOFF.md (the PC session reads it to see what you did).

## 7. Football test (Desmond, Nov 28)
The football TikTok posts show 0 views so far and the first YouTube Short was blocked. Keep posting today (Nov 28) and
tomorrow (Nov 29). If it still shows nothing, Desmond will delete and replace the football account.
