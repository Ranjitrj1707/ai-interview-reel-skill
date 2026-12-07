---
name: ai-interview-reel
description: Turn a two-person interview script into a finished vertical AI video Reel. Use for splitting a script into clips, prompting a video model, checking lip-sync, and editing with captions and sound.
---

# AI interview Reel

Input: a script with a HOST and a GUEST. Output: one finished 1080x1920 mp4.

## 0. Before spending credits
Check the credit balance and price per clip. If the whole set is not affordable, stop and ask whether to trim, split across days, or top up.

## 1. Split the script
- For 8-second clips, budget 18-22 spoken words; more gets rushed or cut off.
- At most 3 speaker turns per clip. Give long monologues clips of their own.
- Keep script order. If trimming, keep the setup, the reveal and the last line.

## 2. Characters
Use original, fictional characters only; never imitate a real person. Keep one reference per character and attach both to every clip.

## 3. Prompt each clip

```
Vertical 9:16 handheld street interview at [location]. Medium two-shot, both people
visible from the waist up, angled toward the camera. LEFT: [host's look], holding the
only microphone, which has a RED foam top. RIGHT: [guest's look], holding no microphone.
First, [speaker A, by look] holds the mic to their own mouth and says: "[line]"
Then A closes their mouth and keeps lips shut, and [speaker B, by look] speaks into
the mic: "[line]" Only one person speaks at a time; the listener's lips never move.
Natural ambient sound, no music. No subtitles, captions, on-screen text or logos.
```

- Describe speakers by look, not name: names make models swap voices.
- State where the microphone is on every turn.
- In one-speaker clips, say ONLY that person speaks and faces the camera.

## 4. Check every clip before editing
1. Transcribe it and compare with the script word for word.
2. Run `python3 scripts/contact_sheet.py clip.mp4` and compare mouths with word timings.
   Frame times run left to right, top to bottom, one every 1/fps seconds.
3. Look for burned-in text, distorted faces or hands, and changed outfits.

Fix in the edit first; regenerate only the failed clip. Free fixes:
- Voice on the wrong mouth: cut to a closed-mouth reaction shot for that line.
- Speaker turned away: reuse their camera-facing footage from the same clip.
- Burned-in text: crop it out.

## 5. Edit
- Cut dead air; hard cut on speaker changes; change shot every 1.5-3 seconds.
- Captions: bold white with black outline, 2-4 words at a time, key words colored.
- Hook text for the first 3 seconds. At most two big impact sounds per video.
- End on a freeze frame of the best reaction.

## 6. Export
Run `python3 scripts/export_reel.py edit.mp4 final.mp4`. Label the video as AI-generated where the platform requires it, then report fixes made and credits used.
