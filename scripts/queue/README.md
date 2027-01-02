# Story queue

The user asked: "start working on as many topics as possible and schedule them, if a certain one blows up or goes viral,
make multiple parts until it loses enough engagement".

## Order (one is drawn at a time: the computer can only draw one video in about 4-7 hours)
**THE USER POSTS (their choice, Dec 31: "post myself").** Metricool Free only publishes 4 YouTube videos a month, so do NOT book through
Metricool. Our 7 bookings there are now drafts. For each finished video: check it, send the user the file with its title, description and
suggested day (list: /home/user/videos_to_post/titles-and-descriptions.md), next free day after Jan 7. Never touch the user's own posts.
Suggested days: customer Dec 31, party Jan 1, giant Jan 2, lost_found Jan 3, fly_once Jan 4, did_you_eat Jan 5, lonely_wind Jan 6, tomorrow Jan 7.
("BOOKED" below is out of date for these.) See what is really up on the public channel page.

1. never_yawn - POSTED Dec 26, 3:40 PM Eastern: https://www.youtube.com/shorts/MpEGUNvEUMQ (no_mirrors posted Dec 26, noon: https://www.youtube.com/shorts/-sSd6cKeOaQ)
2. ghosting - POSTED Dec 27, 10 AM Eastern: https://www.youtube.com/shorts/zUR1pGxL72o
3. literally - POSTED Dec 27, 1 PM Eastern: https://www.youtube.com/shorts/h3bOCCl48DQ
4. crush_sign - POSTED Dec 28, 10 AM Eastern: https://www.youtube.com/shorts/NrGZLPls5Jo
5. late_age - POSTED Dec 28, 1 PM Eastern: https://www.youtube.com/shorts/K2Tu01IMlmE
6. battery_short - 1:25, POSTED Dec 29: https://www.youtube.com/shorts/GLv6ieNjL_8
7. customer_short - 1:22, finished and checked. NOT POSTED on Dec 30: Metricool error (see POSTING PROBLEM)
8. party_short - 1:19 with the quick "husshusshuss" (clip party_quick), BOOKED for Dec 31, 10 AM Eastern
9. giant - 1:19 with the quick "husshusshuss" (clip giant_quick), BOOKED for Jan 1, 10 AM Eastern
   lost_found - 1:04, finished and checked, BOOKED for Jan 2, 10 AM Eastern
   Title: In This Town, the Lost and Found Keeps Lost PEOPLE… Nobody Came for Me
   fly_once - 1:01, finished and checked, BOOKED for Jan 3, 10 AM Eastern (tools/auto/flyplan.py)
   Title: In This Town, You Can Only Fly ONCE… Grandma Saved Hers for 91 Years
   did_you_eat - 1:01, finished and checked, BOOKED for Jan 4, 10 AM Eastern (tools/auto/eatplan.py)
   Title: In This Town, "I Love You" Is BANNED… So Mom Keeps Asking If I Ate
   lonely_wind - 1:03, finished and checked, BOOKED for Jan 5, 10 AM Eastern (tools/auto/windplan.py)
   Title: In This Town, the Wind Takes Anyone Who's ALONE… and I Had Zero Friends
10. tomorrow_short - 1:26 ("Mia was right." snipped out), finished and checked, BOOKED for Jan 6, 10 AM Eastern
   Upload finished videos with tools/auto/upload.sh <file> <name.mp4> (it stops when something is wrong)
   Title: In This Town, NEVER Say "I'll Do It Tomorrow"… Tomorrow Is a Person
11. waiting - 1:00, finished, checked and sent, for the user to post Jan 8 (tools/auto/waitplan.py)
   Title: In This Town, You're Born With a Trophy for What You're Best At... Mine Says "WAITING"
   fine - DROPPED Dec 31: "never say I'm fine" and rain clouds were posted by dozens of channels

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

## Huss
(User, Dec 29: "it should be faster when you say it husshusshuss".) Write it as "Huss. Huss. Huss." in the script: the voice now says it as
one quick word, about 0.6 seconds, no gaps. tools/auto/quickhuss.py fixes a clip that was finished before this.

## New ideas: learn from the big creators, tell our own story
(User, Dec 29: "take ideas from larger creators for future videos, this is getting stale".) Take the THEME of a hit, never its script,
lines, characters, pictures, sound or title. The rule, the jokes and the ending must be ours, not a copy with one detail changed:
YouTube can limit copies, and viewers skip them.
What the biggest ones share (public YouTube search, Dec 29): giants (11M), love rules (9.5M), silence rules (7.3M), one-time powers (5.4M),
a pet or item that shows how cool you are (4.4M), "the monster is scared of us" (1.6M). One huge picture in the first second, a rule you get at once.
Search YouTube for every idea first. The user's favourite channel for this: youtube.com/@inthistownq5v0 (Dec 29, 51 Shorts with public views, middle one 47,000):
- Titles that start "In This Town" / "In This World": middle 105,500. Others: 33,000. (Older videos had more time, so only a hint.)
- "Part" videos: middle 26,000, against 53,000 for the rest; one series went 71k, 15k, 16k, 19k, 33k, 10k. Only make parts of a real hit.
- Title shape: the rule, "...", then what it did to the hero ("It Only Rains on the Rich Side... So I Climbed the Wall").
- One hero, one thing they want, a feeling (family, being left out, growing up). Fewer random jokes about the town.
- The channel complains about people reposting its videos. Learn from the shape only; never redo one of its stories.
Next after giant: lost_found - "In This Town, the Lost and Found Keeps Lost PEOPLE... Nobody Came for Me". Few versions exist (biggest seen 270 views).
The channel already has the user's own "The LOST and Found Eats Kids", so this one must feel different: warm, not scary.
Leo has sat on the shelf for years with a number tag, helps everybody else get found, then learns who has been looking for him. 60-90 s, funny first, then heart.
Giant title: "In This Town, a Giant Is Terrified of Us... So I Asked Him Why"

Themes to use next:
- One-time power: everybody gets one, Leo wastes his by accident
- Something that shows how cool you are, and Leo's is broken
- Silence rule with a funny reason
- A love rule (not "whoever catches you": already done by others)
Dropped as too crowded: homework copy, group project shrink, screen time, 3 a.m. memory, narrator, undo button, secrets backpack.

## Posting
One a day, 10 AM Eastern (see the length rule above). Skip a slot within two hours of any post already in the planner. Never touch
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

## First video with views (Dec 31, 2026)
customer (dQEYfWKrfEk), uploaded by the user in YouTube Studio on Dec 31: 307 views by 8:23 PM Eastern. All 11 posted through Metricool got 0-8.
party (5EHR9mVCRAg) also uploaded by the user Dec 31: 1 view at 8:23 PM. One video is a hint, not proof, that Studio uploads do better: compare the next ones.

Jan 2, 8:23 AM: customer 1,300 views, party 1,200 (both uploaded in YouTube Studio). The three that went out through Metricool on Jan 1-2
got 23, 16 and 0. So: uploads in Studio only. About 1,000-1,400 is the normal first test audience for this kind of story, so this is a
healthy start, NOT a hit yet: for the "taking off" rule compare only with other Studio uploads (median of those), no Part 2 yet.
Not up yet: giant (3) and everything after it.

### What the customer video's Studio numbers say (user's screenshots, Jan 2, 10:05 AM, 41 hours old)
1.3K views, 775 engaged, 594 people, 66.3% stayed / 33.7% swiped, average 0:52 of 1:21 (64%), 23 likes, 0 shares, 0 subscribers, 97.9% Shorts feed.
Watch time: phone 40%, TV 33%, tablet 23%. YouTube gave it two pushes (about 1,050 in the first 9 hours, then about 250 about 29 hours in).
Retention: 135% at 0:00, about 95% at 0:08, about 65% at 0:22, 57.5% at 0:30, about 45% at 0:52, about 40% at the end.
- **The steep loss is the first 22 seconds: town jokes and rules. Leo arrives at 0:19 and the trouble (Jax) at 0:21.5; after that the line is nearly flat.**
- RULE FOR NEW STORIES: Leo and his problem within 8 seconds. At most ONE town joke before him. Rules only when the story needs them, never as a list.
- Already finished ones are better: lost_found, did_you_eat, fly_once (0 s), waiting (8 s), lonely_wind (10 s), tomorrow (10 s), giant (12 s). Left as they are.
- Signs and captions must be readable on a TV across the room and on a phone. One video is one data point: compare with the next ones.
- Metricool caution: "High Five" (Metricool, Jan 2) had 120 views after 3 hours, so Metricool posts are not always dead. Studio still looks better.

### 12. `baby_boss` (being drawn from Jan 2, for the day after `waiting`)
First one with the fast start (rule, boss and Leo's problem by 0:08). The youngest person is the boss: Leo's baby brother. Only Leo "speaks baby", and he makes it up.
Theme from a 3.8-million-view hit; story, jokes and lines are ours. The user said on Jan 2 that using other creators' ideas is fine: don't spend time hunting for unused rules.
Title: In This Town, the YOUNGEST Is the Boss. Only I Speak Baby 👶👑

## Why the videos get no views (checked Dec 28, 2026, 10:30 PM Eastern, public YouTube pages)
- All 14 videos on the channel had 0-8 views, whatever the style or the way they were posted. YouTube is not giving the channel
  its usual first test audience. Channels with 19 and 44 subscribers got about 900-1,400 views in a day with nearly the same story.
  So these numbers say nothing yet about hooks, voice or length. Cause not proven; the owner has to look in YouTube Studio.
- The trend is very crowded. Nearly every idea in the queue already exists many times, and most copies stop at 1,000-2,000 views.
- Before writing a story: search YouTube for it. If many versions exist, change the twist or pick another idea.
- Titles: rule + what it cost the hero ("In This Town, Your Phone Drains YOU. She Gave Me Her Last 50%"), not the rule alone.
