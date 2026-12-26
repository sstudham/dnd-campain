# Session 21 production reference

**Approved December 26, 2026.** Follow the [standing standard](../../../MEDIA-STANDARD.md). For game night use the [ASUS handoff](../ASUS.md). The optional editing materials here are separate from the 46-file table kit.

## Compare a future film

| Example | What to check | Frames from the final export |
| --- | --- | --- |
| [Previously](../Show/01-Previously.txt) | Minn asks, the party carries Mek, then Minn receives him. The four plate shots agree at 1:05, 1:56, 2:15 and 2:19. At 2:38 see Pat-Benatar’s own hand, then the scale in detail. | [Opening](review/1-1.jpg) · [Approach](review/1-2.jpg) · [Lair](review/1-3.jpg) |
| [The Five](../Show/02-The-Five.txt) | Remind them what one claw could do. At about 0:39 the light, blast, debris and settling dust make the bow meaningful. Stop for Floyd GoldSeeker. | [Power](review/2-1.jpg) · [Bow](review/2-2.jpg) |
| [The Intrusion](../Show/03-The-Intrusion.txt) | Frozen sparks, moving foot, closed fist, vanished camp. Keep the visitor’s plea clear. | [Eight shots](review/3-1.jpg) |
| [The Wreck](../Show/04-The-Wreck.txt) | Brother Kai stays down until Floyd helps him. The wave marks the new version of events. | [Eight shots](review/4-1.jpg) |
| [The Brothers](../Show/05-The-Brothers.txt) | His breath precedes his open eyes. The vision stays distinct from the return of the body. | [Four shots](review/5-1.jpg) |
| [The Door](../Show/06-The-Door.txt) | Two hands braced, a glance, one released, light fading. Leave the destination open. | [Five shots](review/6-1.jpg) |

## What to keep

* [Shot list and images](SHOTS.md) links every illustration to its spoken cue. The 88 inputs have 88 different digests. There are 75 originals here and 13 linked from the kit. [55 retained prompts](PROMPTS.md) are working directions, including some references to older drafts. Check the finished frame and actual log before using any detail. Do not put a shot back into a future film.
* [Edit timings](shots.json) identifies each shot by source, SHA-256, starting frame, frame count and FFmpeg filter. Relative paths start in this folder. The [dust effects](dust) accompany The Five. Render each still through its filter for the specified frames at 24 fps, concatenate in order, then add the matching [lossless stereo mix](audio) and [SRT](../Show). Filters use Georgia for location labels on Windows. The display kit requires neither FFmpeg nor a voice generator.
* Use [the approved voice track](../Show/01-Previously.mp3) as the listening reference. “Narrator A” is Scott’s selection, not a guaranteed provider preset. The Sound tool supplied the main narration. The cut used expressive narration in passages, trimmed pauses, pitch-preserving tempo multipliers of 1.065 and 1.08 for The Five, with longer dramatic holds where earned. These are settings for those takes only. The wizard and visitor had separate takes. The release kept effects under speech, aimed near −15 LUFS with peak headroom and used 256 kb/s stereo AAC. Listen before reusing settings.
* Each FLAC decoded to the same samples as the final 48 kHz stereo WAV used for the film. The recap uses the corrected “and a plate” take. Full-length audio and sampled video were reviewed, each shot inspected and captions checked. The final films measured about −15.4 to −15.7 LUFS. Offline controls can be tested on a complete copy with `node check-player.cjs` from this folder. It checks cues, captions, stills, end states and wreck controls. It cannot verify speakers, visual quality or a live connection.

The [approved playback revision](https://github.com/sstudham/dnd-campain/tree/9c22e3134b3d805235a4c9eff461a83e61150541/output/session21) is the exact release reference. Current GitHub main governs the ongoing campaign. A later table decision always takes precedence over an unused scene.
