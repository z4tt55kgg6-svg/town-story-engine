# Story queue

The user asked: "start working on as many topics as possible and schedule them, if a certain one blows up or goes viral,
make multiple parts until it loses enough engagement".

## Order (one is drawn at a time: the computer can only draw one video in about 4-7 hours)
1. never_yawn - POSTED Dec 26, 3:40 PM Eastern: https://www.youtube.com/shorts/MpEGUNvEUMQ (no_mirrors posted Dec 26, noon: https://www.youtube.com/shorts/-sSd6cKeOaQ)
2. ghosting - POSTED Dec 27, 10 AM Eastern: https://www.youtube.com/shorts/zUR1pGxL72o
3. literally - POSTED Dec 27, 1 PM Eastern: https://www.youtube.com/shorts/h3bOCCl48DQ
4. crush_sign - POSTED Dec 28, 10 AM Eastern: https://www.youtube.com/shorts/NrGZLPls5Jo
5. late_age - POSTED Dec 28, 1 PM Eastern: https://www.youtube.com/shorts/K2Tu01IMlmE
6. battery_short - 1:25, for Dec 29, 10 AM Eastern (check that the booked post holds the short video, not the 2:50 one)
7. customer_short - 1:22, finished and checked, for Dec 30, 10 AM Eastern
8. party_short - 1:23, DRAWING since 12:35 AM Eastern, Dec 29 (29 scenes, tools/auto/partyshortplan.py), for Dec 31, 10 AM Eastern
9. tomorrow - written as 2:56: make a 60-90 second version first (like partyshortplan.py), then draw
10. fine - written as 2:51: same

**Voice: free Kokoro `am_adam`, approved by the user on Dec 26** (ElevenLabs credits ran out). settings.json needs
`provider` kokoro, `kokoro_voice` am_adam, `kokoro_tempo` 1.03, `kokoro_pitch` 2.2 (user asked for a bit higher and a tiny bit faster).
Only ghosting keeps its ElevenLabs recording. Do not swap to any other voice without asking.

**Story voices** (user, Dec 26: "make Adam a bit more expressive, give people short dialogue every now and then"): every new video
has "say" lines, added in the plan script with `say.apply(...)` (tools/auto/say.py). `python make_video.py voice <name>` then uses
audio_tools/cast_voice.py: a livelier Adam tells the story (he is Leo), each character has their own free voice (CAST list), the
mouth moves (`<face>_m.png`) and the caption changes colour. Aim for 10-25 short spoken lines in a story. Check: "final" 165-179 s.

**ONE town story a day, 60 to 90 seconds each** (user, Dec 28: "yes, switch to one a day at 60-90 seconds"). One-week test from the
first short video; then compare views and ask the user. Replaces "2 a day" and "2:45 to 3:00". About 300 words; put `"seconds":84` in the plan.
Post at 10 AM Eastern, at least 2 hours from the user's own posts. A finished long video can be cut without drawing again:
`python3 tools/auto/shorten.py <clip> <new clip> <beats to keep> --go`.

**Memes** (user, Dec 28: "start adding popular memes into the videos, like huss huss huss"): every new story gets 3 to 5 current
memes, written as jokes that fit the story, never pasted on top.
- Look up what is popular when writing; drop old ones. Late Dec 2026: "huss huss huss" (everybody is out partying, one person is
  home grinding and puffing "huss, huss, huss"; from a Roblox "in this town" video, Nov 2026), 6-7, aura (+1000 / -1000), "cooked", crash out.
- Our own voices and drawings only: never copy the original clip, its sound or its music. Skip anything rude or about real people.
- `HS(who,[w..])` in tomorrowplan.py / fineplan.py is the "huss" arm pump, one per word.

## Ideas, no script yet
- Copy someone's homework and you turn into them (swap avatars)
- Do nothing in a group project and you shrink
- Leave the group chat and everybody forgets you exist
- At 3 a.m. the town replays your most embarrassing memory on the school wall
- Your screen time is announced out loud every night

## Posting
Up to three a day, Eastern: 10 AM, 1 PM, 7 PM. Skip a slot within two hours of any post already in the planner. Never touch
posts the user made. Only post a video after every scene was looked at. Never post a rushed or near-copy video to fill
a slot (YouTube limits channels that mass-post repeated content).

## When one takes off
Views: Metricool getAnalyticsDataByMetrics, brand 9280054, metrics YTVV02 (time) YTVV17 (title) YTVV05 (link) YTVV06 (views)
YTVV08 (average seconds watched) YTVV09 (likes) YTVV11 (comments) YTVV12 (shares). Empty until Metricool has synced.
- **Taking off** = at least 48 hours old with 10,000+ views, or 1,000+ views and at least 3 times the channel's usual (median)
  Short at the same age. Under 48 hours: only if it already has 10,000+ views.
- Then the next part jumps to the front of the queue: "Part 2", same cast and rule, a NEW problem and twist, and it must
  make sense to somebody who missed part 1. Read the views and average watch time first.
- **Keep going** while each new part, at 48 hours, gets at least half the views of the part before it and is still above the
  channel's usual. **Stop** the series when a part misses that; go back to new topics.
- Draw no more than one part ahead, so a fading series doesn't waste a day.

## Why the videos get no views (checked Dec 28, 2026, 10:30 PM Eastern, public YouTube pages)
- All 14 videos on the channel had 0-8 views, whatever the style or the way they were posted. YouTube is not giving the channel
  its usual first test audience. Channels with 19 and 44 subscribers got about 900-1,400 views in a day with nearly the same story.
  So these numbers say nothing yet about hooks, voice or length. Cause not proven; the owner has to look in YouTube Studio.
- The trend is very crowded. Nearly every idea in the queue already exists many times, and most copies stop at 1,000-2,000 views.
- Before writing a story: search YouTube for it. If many versions exist, change the twist or pick another idea.
- Titles: rule + what it cost the hero ("In This Town, Your Phone Drains YOU. She Gave Me Her Last 50%"), not the rule alone.
