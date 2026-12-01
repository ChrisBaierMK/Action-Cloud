# Style sheet (draft 1, 24 November 2026: not yet approved by Chris)

Every rule has a number and says where the number comes from:
**measured** = measured in a reference file in this workspace (`refs/<id>/measure.json`, method in
`research_notes/Short form video craft research/reference_measurements.md`);
**research** = from the web research notes, which rest on search summaries and are mostly vendor or practitioner
claims; **choice** = my decision where nothing better exists. A revision from Chris becomes a rule here, with its date.

References: cutting from Chris's own reels (chris.baier `DZ3Hwu9oBBP`, 12,230 likes; mk.1930.events `DSA-ilwjK07`);
captions from three nrth.media reels (`DehuY5rM32a`, `DTarmMwkXqn`, `DfFq-QZBIsl`). A sixth link (`DaCq7dmIIl8`)
could not be downloaded. Five videos are a style sample, not proof of what performs.

## 1. Format

| Rule | Value | Source |
|---|---|---|
| Canvas | 1080 x 1920, H.264, AAC 48 kHz | measured (all five) |
| Frame rate | 30 fps (the render kit's rate); Chris's own reels are 30, the caption references 24 | measured / choice |
| Length | tutorial 20-35 s; story or venue piece up to 90 s | measured: 24.9-36.1 s and 96.8 s |

## 2. Cutting

| Rule | Value | Source |
|---|---|---|
| Cut rate | 3.6 to 4.9 cuts per 10 s | measured (all five) |
| Median shot | 1.5 to 2.7 s | measured |
| Longest speaker shot, tutorial | 4.6 s | measured `DZ3Hwu9oBBP` |
| Longest shot, story piece | 12.7 s, once | measured `DSA-ilwjK07` |
| Silence left between phrases | 0.3 s at most, unless action footage and music fill the gap | measured: longest pauses 0.30-0.62 s; the one 2.88 s gap is covered by action |
| Speaking rate after the edit | 3.4-4.1 words/s English, about 2.6 words/s Romanian; no speed-up beyond x1.15 | measured / choice |
| Reframe between neighboring speaker shots | x1.05 to x1.10 | measured medians 1.052-1.099 |
| Face on screen | 20-64% of the time; never hidden longer than 9.5 s | measured |

Structure for a tutorial, read from `DZ3Hwu9oBBP` frame by frame:
1. Title line to camera in 1.5 s or less. The finished result is on screen by 0.5 s.
2. One step said to camera, then a cut to footage that shows exactly that step, then back to the speaker.
3. Every return to the speaker uses a new position or framing. Two speaker shots with the same framing never sit
   next to each other, which is why there are no visible jump cuts.
4. Steps are numbered out loud. Cuts fall on phrase boundaries.

Structure for a story piece, read from `DSA-ilwjK07`: open on an action while talking, then a seated section with a
cut every 1-1.5 s and small reframes; B-roll as a horizontal band across the middle of the frame with the speaker
still visible above and below.

## 3. Captions: the "editorial" system (`remotion/src/editorial/Editorial.tsx`)

| Element | Value | Source |
|---|---|---|
| Main face | Inter, Black 900, tracking -0.045 em, sentence case | measured sizes; font is a visual match, not a file identification |
| Accent face | Instrument Serif Italic, set about 1.2x the sans beside it | same |
| Accent color | one per video, on serif words only. Reference red #E64E4D; the references switch it to the sponsor's brand color | measured |
| Other colors | white over footage; ink #272428 on light cards; card field #F2F0F3; pill #0E0E0F | measured |
| Hook | stacked centered block, middle of frame (y 690-1227), one beat per line, sans and serif lines mixed, sans about 130 px, line pitch about 107 px, block about 676 px wide | measured |
| Running captions | 1-3 words (4 at most), semi-bold 600, 48 px, centered at y 1174 (61%). An emphasized word drops to its own serif line below | measured |
| Callout for a key line | 2-3 stacked lines, 76-82 px, at most 860 px wide, centered at y 1180 | measured |
| Spoken call to action | about 104 px, line pitch about 115 px | measured |
| Keyword pill | black pill, center y 603, accent disc 145 px with a comment icon, keyword in caps (cap height 54 px); switches to a send icon and "In your DMs" | measured |
| Light card | small caps label (cap height 28 px, tracking 0.16 em), big line about 148 px, second line about 70 px | measured |
| Motion | each word arrives on its spoken time with a blur that clears in 5-7 frames; blocks leave with a 4-5 frame fade. No outline, no box behind text, no bounce | read from frames / choice for the frame counts |
| Where text may sit | nothing below y 1330; nothing in the right 120 px; lists start at y 303 or lower | measured: no reference puts text in the bottom quarter |

Open point for Chris: 48 px running captions are what the references use, and they are small. Tool vendors
recommend 60-75 px (research). First real edit: render both and pick.

Emphasis rule (choice, from how the references use it): at most one serif word per caption and about one per 2-3
seconds; pick the word that carries the meaning (the product, the number, the result), never a filler word.

## 4. Sound

| Rule | Value | Source |
|---|---|---|
| Master loudness | -14 LUFS integrated | measured: references -14.2 to -14.8; research: only YouTube documents -14 |
| True peak | -1 dBFS at most | choice; references peak at -0.3 to -0.8 |
| Music bed under speech | 18-24 dB below the voice | research (practitioner range); both of Chris's reels carry a clear bed |
| Music where nobody speaks | may rise to 6-9 dB below the voice level for an action passage, back down 0.3 s before the next word | choice |
| Sound effects | at most one per 2-3 s, 12-18 dB below voice peaks, on a visible event only | choice (editing skill default); research found nothing measured |
| Music source | licensed only: the platform's own library added at upload, or a paid library whose license covers commercial use | research: TikTok and Instagram both restrict business accounts |

Measured on both of Chris's reels: the beat detector finds no steady beat in the mix. The cuts follow speech and
action, not the music. Music is a bed and a mood, plus lifts in the gaps.

## 5. Opening and ending

| Rule | Value | Source |
|---|---|---|
| First sentence | 2.5 s or less | measured: 1.4-3.3 s in the four English references; the 7.5 s opening is the outlier |
| Result or product on screen | inside the first second | measured `DZ3Hwu9oBBP` (0.5 s) and all three caption references |
| On-screen hook | the spoken line itself, stacked; no second headline | measured |
| Call to action | one, spoken as the last sentence, plus the keyword pill when it is a comment keyword | measured: all four English references |
| Risk on comment-keyword calls to action | Instagram said in June 2024 that posts asking for a specific word in comments may not be recommended, and also that using comments and messages for leads is not engagement bait. Unresolved | research, relayed by search, not read on the page |

## 6. Checks before anything is shown

Size 1080x1920 and duration equal on audio and video; loudness -14 +/- 0.7 LUFS and true peak at most -1 dBFS;
every cut edge passes the audio edge check; captions match the transcript word for word; no text in the zones above;
no text over a face (render audit); a contact sheet at 2 frames per second read once from start to end.

## 7. Revisions from Chris

| Date | His words | What it changes |
|---|---|---|
| 27 November 2026 | "Stop, just make some cinematic cuts and write a caption on the clip this or gta 6" | For a quick trend montage: do not research the trend at length and do not narrate. Cut, grade, put the one caption on, deliver. Keep trend research to what can be measured in a few minutes. |

| 27 November 2026 | "Search for a gta6 color filter and make it that way and 500 kg" | The "vice" look in `edit/gta6/look.py`: pink-to-orange sunset sky applied only to the bright upper frame, warm highlights, teal shadows, saturation up, slight haze. No official filter or published values exist; this is the look people mean. "500 kg" is shown as given, with no label, from the first rear view on. The accent moved from the wrap's orange to cyan, which holds against a pink sky. |

| 27 November 2026 | "Make a 45 second clip", with a Spotify link to "Flower In A Hurricane" (Justice, GTA VI score) | A long music montage is cut on the song's bar grid: tempo measured on the public preview (125.9 BPM, taken as 126, confirmed by one listing), 24 bars = 45.7 s, shots of half a bar, one bar or two bars. The song is never put into the file: it is a commercial recording and is added in the app. Footage that is too short for the length is stretched with detail framings cropped from the 4K frames, not with repeats of the same framing. |

| 27 November 2026 | "Take 500 kg out. Take out the first clip with the headlights off" | The 45-second reel carries one caption only. Every shot from the lights-off clip is gone and the reel opens on the lit headlights. My reading, not his words: open on the strongest live frame, without a build-up shot before it. |

| 27 November 2026 | "You made it look like shit. Make the colors more natural." (about the pink-sky "vice" look) | Natural color is the default from now on: the `natural` look in `edit/gta6/look.py` (no tint, no vignette, no haze; contrast 1.06, saturation 1.10, a small correction of the phone's cool cast measured on the asphalt). A stylized look is never applied on my own reading of a request: show two or three test frames first and let him pick. The darkening behind a caption stays at 0.2 or less, so it does not change the sky. |

| 1 December 2026 | "with the exact RAM ... generate after the exact pictures that we have of the RAM. Okay, so no invented shit." and "Do not distort, modify, or do anything with the colors, logos, size, scale, or anything." | My first reading, which he rejected the same day (next row but one): lay the pixels of his own pictures back over the generator's truck. What stands from it: the truck must be recognizably his, with its real wrap, lettering and load. |

| 1 December 2026 | "the flag is not connected to the hook, you need to make it look more realistic, everything in the picture should look 100% realistic" and "the motion the movement, the tires on the snow, the flag" | The pole stands in a mount on the tow hitch, one continuous pole from the hitch to the flag, in a view where the hitch can be seen (from behind). Wheels spin and carry snow, spray and tracks come from the tires, the flag is cloth in an airflow. Every still is checked at full size before he sees it. |

| 1 December 2026 | "Make 3 different angles make the cars suspension work and make the car be real 3d, the angle of it is a bit off", then "I showed you the pictures of the truck that you can generate it properly, not that you take the exact angles" and "The truck had to be the real one" | His pictures are references for the generator, not pixels to paste. The truck is generated as a solid 3D vehicle from new camera positions and has to be his real truck: shape, wrap layout, lettering, wheels, load. A pasted photo reads as flat, its angle does not fit the scene, and its suspension cannot move. The price is drift in small print, so every result is checked against his pictures at full size. A truck piece is cut from several angles, not one shot. |

| 1 December 2026 | About the rear angle: "The car is distorted and it's not running straight. It's like the front wheels are more to the left than the rear wheels ... You need to move the camera more to the right." and "the flag is not in the middle of the truck. It should be straight up from the hitch, not to the side." | A chase shot is taken from almost straight behind, on a long lens from further back, never as a wide three-quarter view: the truck's centre line points at the road's vanishing point and its front wheels run in line with its rear wheels and its tracks. The pole stands on the hitch itself, on the truck's centre line, and rises vertically; no side bar, no offset socket. |

| 1 December 2026 | "The real number plates are coming out fucked. On ... the side shot, the sleds are a bit twisted on the deck ... the car is a bit distorted, so the aspect ratio is a bit off. Like the doors are a bit too short. You have to like balance it to the real pictures to see the size." Also: "In the rear view shot, the car is a bit too narrow", "front size aswell" | Every generated view is measured against his pictures before he sees it: wheelbase a little over four tire diameters, four full-length doors, rear and front face about as wide as the roof is high, the tail lamp about three plate heights tall. The plate's characters are spelled out in the prompt and read back in a close-up. The sleds stand parallel to the truck, both pointing forward. A view that measures narrow is regenerated, or widened by a few percent when only that is wrong. |

| 1 December 2026 | "when you do the motion, you have to take care that the car is not drifting, that it is rolling ... it is drifting towards the sides always. It has to roll off in the direction where it has to roll." | The truck rolls along its own length axis and holds its place in the frame. The camera is locked to it: no orbit, no reframing. Each shot is measured (`edit/ram-flag/cut3.py check`): how far the truck wanders sideways, as a share of its width. A slow wander of a few percent is taken out in the cut; more than that and the shot is redone. The video model must start exactly on the still (an image-to-video mode), or it slides the truck into place. |

| 1 December 2026 | "With the picture from the rear, you have to generate the flag coming towards us, not to the side. Because in the other clips, the angle is different. So we have to keep the angle of the flag the same." Also "the flags position" (front), and about the side view: "zoom out and put it on the rear coming from the hook", "It has to be behind the truck." | The flag streams straight back along the truck's axis in every shot, so it looks different from each camera but is the same flag in the same wind: away from the lens in the front view, flat-on in the side view, toward the lens in the rear view. The pole stands on the hitch, behind the truck, on its centre line. The side view is wide enough to hold the whole flag. |

| 1 December 2026 | "make all the shots in a sunny day" | Clear sky, low sun, crisp shadows, no snowfall, the same light in all three shots. |

| 1 December 2026 | "in the last shot the movement and the trees dont look realistic" | Start pictures are sharp everywhere (a fast shutter, no motion blur painted in): a blurred start picture makes the video smear the trees into streaks. Speed is moderate (about 45 km/h), trees pass with parallax and stay trees. |

| 1 December 2026 | "we need a speed of 50 kmh on all videos, the truck should have a natural suspension movement on a ruged road, it is driving to slow, give the same directions for each shot, the camera movements are to steady, it is not natural, we need a bit of movement to make it look real" | One directions block, word for word the same in every shot of a piece: 50 km/h (measured afterwards with `edit/ram-flag/take.py --side`, as a lower and an upper bound, with the truck's length on screen measured and not estimated; this piece's side takes came out at roughly 30 to 45), a rough rutted road with the suspension working, the truck rolling straight, a drone camera that floats a little, the flag snapping in the airflow. Only the camera position differs. A shot that comes out locked like a tripod is not used as it is. |

| 1 December 2026 | "we need to create a 60 second video" | A long piece is built from about ten camera setups (three hero angles, wide, high, wheel, flag, close views), about 33 shots on the song's bar grid, no piece of footage shown twice. 35 bars at 140 BPM is exactly 60.0 s (the first versions ran 36 bars, 61.7 s). |

| 1 December 2026 | About the first 60-second cut: "Cut out the close-up on the wheels. I don't like them." | No wheel close-ups in a vehicle piece. Close views are of the lettering, the load, the front and the rear, with the whole wheel inside a larger picture. |

| 1 December 2026 | "cut out the shot where the snowmobiles are moving, like the tracks of the snowmobiles are spinning. Cut that out." | Cargo does not move. In every shot that shows the load, the sleds' tracks and skis are checked on neighbouring frames at full size before the shot goes into a cut, and the directions say that they do not turn. (The shot was the rear view rendered with its first and last frame pinned to the same picture: with the truck held still, the model moved the tracks instead.) |

| 1 December 2026 | "The first shot should be the one from the side. That's really good. So the Romanian flag, the first Romanian flag, you cut out." | Open on the best wide shot of the whole subject, here the side view with the flag streaming behind the truck, for two bars. No detail shot before it. The side view is the shot he likes most in this piece. |

| 1 December 2026 | About the second 60-second cut: "Remove the shot from the front. I don't like it. Like everywhere it is, remove it." | When he rejects a shot, every piece of that camera setup goes, in every take, and he is told which setups that covered. Here two setups show the truck from the front (the low close one on the grille and the wider one with the flag behind): both went, six pieces. The piece is carried by side, rear, high and close views. My reading, not his words: it is about these generated front views in this piece; no front view comes back here unless he asks, and for a later vehicle piece a front view is shown as a still first. |

| 1 December 2026 | "why we don't have sound in it, the song that they wanted." | A silent file surprised him, although the delivery said the song goes on in the app. Minutes later: "I just put it from Instagram Music." So the route stands: a commercial song goes on in the app (licensed there), not into the file. What changes is the delivery: say in the first line that the file is silent and that the song is added from Instagram Music, with the start time and the time of the first cut to line the beat up. If he sends the song as a file instead, `edit/ram-flag/song.py` puts it under the cut on the beat. |

| 1 December 2026 | "use this song from 0:40 sec" (a YouTube link: "România Mea") | As on 27 November: the song is a commercial recording and goes on in the app at posting, from 0:40. YouTube cannot be downloaded from a cloud server. |

## 8. Trend montage without speech (first made 27 November 2026, "This or GTA 6?")

| Rule | Value | Source |
|---|---|---|
| Length | 5 to 9 s | measured: two launch-week trend examples run 5.8 s and 7.8 s (19.6M and 6.8M views); this reel 8.8 s |
| Text | one line, on screen from the first second to the last frame | measured: both examples |
| Cuts | 1-2 in the examples; 4 in ours, one shot per clip he sent | measured / choice |
| Sound | the footage's own sound, mastered to -14 LUFS; a platform sound is added by him in the app | measured: both examples use original sound |
| Caption place | top of the frame (center y about 440) over a top shade when the subject fills the middle and lower frame | choice, checked on stills |
| Accent | the subject's own color on the one emphasized word (here the wrap's orange, brightened to #FF6B0F) | measured from the footage / choice |
| Color | natural (see the revision of 27 November); never a stylized filter without showing test frames first | his revision |
