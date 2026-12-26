# Making and posting Shorts automatically

How the videos in this copy get made, so the work can pick up again on a fresh computer.

1. Script: `scripts/<name>.md`, copied to `bounce/clips/<name>/script.txt`. At least 1:30 long. Written for teens and
   older (not for under-13s): older characters, sharper jokes. New idea each time.
2. Voice: `python3 make_video.py voice <name> --target 200` (the high target stops a second speed-up). settings.json
   "voice": provider elevenlabs, elevenlabs_voice pNInz6obpgDQGcFmaJgB (Adam), speed 1.0, stability 0.3, style 0.45,
   tempo 1.4, pitch 1.5. The log must say "voice made with elevenlabs": if it fell back to a free voice, stop and tell
   the user. The key lives in keys.env or the environment's saved secrets, never in git.
3. Plan: a script like `yawnplan.py` writes plan.json (paths inside are from the first computer). Run
   `make_video.py check`, then `stills.py` and look at every picture.
4. Draw: `preview.py <clip> 540x960 8 preview 4`. It resumes: run it again after a time limit.
5. Check: ffprobe, black/silence detection, contact sheets of the whole video. Send it to the user.
6. Post: put the mp4 on the `claude/finished-videos` branch, use its raw link in Metricool (YouTube, type short,
   public, not made for kids, category ENTERTAINMENT). Slots, story order and the rules for
   making parts of a hit are in `scripts/queue/README.md`. Never clash with
   posts already in the planner. Confirm that it published.
