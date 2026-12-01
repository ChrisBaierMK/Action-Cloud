# The truck with the flag: what was sent to Higgsfield (1 December 2026)

References he sent: two one-shot reels (`refs/DaTGVe0tV8O`, 20.4 s, 0 cuts; `refs/DBu5xe8Rswf`, 8.0 s, 0 cuts), both a
vehicle with a flag about twice its length on a mast, filmed from the ground alongside, the vehicle small in the frame
and held in one place. Song he named: "România Mea" from 0:40, to be added in the app.

`<PLATE>` below stands for the number plate as it is on the truck (written out in the prompt that was sent, kept out
of this file).

## Still (the one delivered)

Model `gpt_image_2_6`, quality `max`, resolution `2k`, aspect `9:16`, 7 credits. References: `work/canvas_R.png` (the
truck cut out on gray, placed by `compose.py canvas`) and `work/flag_ro.png` (the flag's design).

> Edit the first image. It shows a real pickup truck seen from behind on its left side, carrying two snowmobiles on a
> rack above its bed, cut out on a plain gray background. Keep the truck body and both snowmobiles exactly as they are:
> same position in the frame, same size, same angle, same proportions, same paint colors, same lighting, the glowing
> red tail lights, and every sticker, logo, letter and number unchanged - the white 'moto24.ro' lettering, the '24'
> shield, 'Klim', 'FXR', '509', 'POLARIS', the ram's head on the tailgate and the number plate '<PLATE>'. Do not
> redraw, restyle, relight or clean the truck body.
>
> Turn the gray background into a real photograph: a single frame from a drone chase shot in a snowy Carpathian spruce
> forest at blue hour, in the same dim, cool dusk light that is already on the truck. The camera follows close behind
> the truck on its left side, at tail-light height, never from above. The truck is really driving at speed on a forest
> road of packed snow: all its wheels are spinning, with rotational motion blur on the black spokes, and the tire
> treads are packed with snow. Each rear tire throws a rooster tail of powder snow backwards and a cloud of snow dust
> hangs low behind the truck. The tires press into the snow and leave two fresh tire tracks behind the truck that run
> to the bottom of the frame. The headlights light the road and the falling snowflakes ahead of the truck. Steady
> snowfall. The trees at the sides and the snow surface close to the camera are streaked with motion blur; the truck
> itself is sharp.
>
> The flag: a heavy-duty steel flagpole holder is plugged into the truck's tow hitch receiver below the number plate
> and secured with a hitch pin. Its square steel bar runs from the hitch to the right, past the right-hand end of the
> rear bumper, and ends there in an upright steel socket; a short diagonal steel strut braces the socket to the bar.
> One single continuous black steel flagpole stands in that socket and rises straight up beside the right tail light
> to about three times the height of the truck, almost to the top of the frame. The pole does not cover the tailgate,
> the ram's head or the number plate. From the pole flies one gigantic Romanian flag made of heavy nylon, clipped to
> the pole along its whole blue edge, far bigger than the truck, streaming straight back toward the camera in the
> airflow and sweeping across the upper right of the frame, with real cloth folds, stitched seams between the bands
> and slight motion blur at its flapping free end. The flag's design is the second image: exactly three equal vertical
> bands - blue next to the pole, yellow in the middle, red at the free end - no emblem, no coat of arms, no text.
>
> It must look like an unedited photograph taken with a real camera: natural colors, realistic exposure, fine sensor
> grain, no CGI look, no illustration look, no glow. No people, no other vehicles, no added text, no watermark, no
> border. Vertical 9:16.

Two results. `R2_b` was dropped: its flag hung on a second pole that ended in mid-air. `R2_a` has one pole from the
hitch mount to the flag; it crosses the tailgate, so `work/keep_R2_a.json` keeps the pole in front when the photo's
pixels are laid back (`compose.py finish R work/results/R2_a.png work/keep_R2_a.json`).

## Video

Model `seedance_2_5`, mode `omni_reference`, start image = the finished still at 1080x1920, `9:16`, 8 s, no audio.
Draft (`draft: true`, 480p): 24 credits, job `e03ece34-7033-4130-8f85-56b9c39c1b74`. Finalizing that draft at 1080p:
128 credits, not run (needs his yes).

> One continuous shot, no cuts, real drone footage. The camera is a chase drone flying low behind the pickup truck on
> its left side at tail-light height, matching the truck's speed exactly, so the truck keeps exactly the same position,
> size and angle in the frame from the first frame to the last. No zoom, no orbit, no push-in; only the slight natural
> float of a drone.
>
> The truck drives straight ahead at a steady 60 km/h on a forest road of packed snow, at blue hour in falling snow.
> Real vehicle physics: the wheels rotate fast and continuously in the correct direction, the tire treads are packed
> with snow, and each rear tire throws a steady rooster tail of powder snow backwards that spreads into a low cloud and
> drifts toward the camera. The body moves slightly on its suspension over the uneven snow. Two fresh tire tracks
> unroll behind the truck toward the camera. The road surface streams toward the camera and the spruce trees on both
> sides rush past with strong parallax and motion blur. Snowflakes fly past the lens. The headlights light the road and
> the snowfall ahead; the tail lights stay on.
>
> The giant Romanian flag is heavy nylon in a 60 km/h airflow: it streams straight back toward the camera and snaps and
> ripples hard, with waves travelling from the pole to the free end, never hanging limp, never changing its three
> vertical bands: blue at the pole, yellow in the middle, red at the free end. The steel flagpole stays fixed in its
> hitch mount and only flexes slightly.
>
> The truck itself must not change: same dark gray paint, same white 'moto24.ro' lettering, '24' shield, sponsor
> logos, ram's head on the tailgate, number plate '<PLATE>' and the two snowmobiles on the rack, all sharp and stable,
> no morphing, no flicker. Photorealistic, natural colors, real-time speed, no slow motion, no text, no people.

Measured on the draft (193 frames, 24 fps): the truck's middle stays within 2.6% of the frame width and 1.2% of its
height; its size changes between -2.5% and +5.1%; `lock.py` followed it on 193 of 193 frames (fit 0.92 to 0.96).

# Second approach, same day: three angles, the truck generated in 3D

Chris: "Make 3 different angles make the cars suspension work and make the car be real 3d, the angle of it is a bit
off", then "I showed you the pictures of the truck that you can generate it properly, not that you take the exact
angles. The truck had to be the real one." Nothing is pasted in this version.

## Stills

Model `gpt_image_2_6`, quality `max`, `2k`, `9:16`, 7 credits each. References, in this order: `work/refs/ref1_front_left.jpg`
(his picture 1), `ref2_left_side.jpg` (his picture 3), `ref3_rear_left.jpg` and `ref4_rear_right.jpg` (the 4K frames
behind his pictures 2 and 4, in his screenshots' colors), then `work/flag_ro.png`.

Every prompt is: opening line, the truck block, one camera block, the scene block, the flag block, the realism block.

> A real photograph: one frame from drone footage of a pickup truck driving on a snowy forest road with a giant flag.

Truck block:

> The subject is the real pickup truck in the first four reference images: photos of one and the same truck from its
> front left, its left side, its rear left and its rear right. Reproduce this exact truck faithfully, as a solid
> three-dimensional vehicle seen from the new camera position described below: a dark gray RAM 1500 crew cab on black
> multi-spoke wheels with all-terrain tires, wearing its wrap exactly as in the photos - red, orange and yellow
> slashes, large white 'moto24.ro' lettering along each side, the '24' shield with flames on each rear quarter, white
> mountain outlines, the small logos 'Klim', 'FXR', '509' and 'POLARIS' along the sill, 'menzi muck' on the front
> door, the Romanian number plates '<PLATE>' - and the flat sled deck over the bed carrying the same two snowmobiles
> side by side. Same shape, proportions, colors, lettering and logo positions as in the photos. Do not invent
> graphics, do not change, misspell or mirror any text. Take only the truck from the reference photos; ignore their
> backgrounds.

Camera blocks:

> FRONT. Camera: a drone flying backwards, low, ahead of the truck on its left side, at headlight height, about eight
> metres away, 35 mm lens. A front left three-quarter view: the grille with its RAM lettering, the lit headlights, the
> front number plate and the whole left side with the 'moto24.ro' lettering are visible. The truck drives toward the
> lower left, fills about 60% of the frame width and sits in the lower half of the frame; the pole rises behind the
> snowmobiles and the flag streams back behind the truck toward the upper right. Trees stand on both sides of the road.
>
> SIDE. Camera: a drone flying parallel to the truck on its left side, at door-handle height, about fifteen metres
> away, 50 mm lens, over a snowy verge beside the road, so nothing stands between camera and truck; the spruce forest
> rises behind the truck. A true side view of the truck's left side: the truck faces the left edge of the frame and
> drives from right to left, so all lettering reads the right way round. It fills about 45% of the frame width and
> sits in the lower third, toward the left. The hitch mount and pole are at its rear, on the right, and the flag
> streams back to the right, flat-on to the camera, toward the right edge of the frame.
>
> REAR. Camera: a chase drone flying low behind the truck on its left side, at tail-light height, about eight metres
> away, 35 mm lens. A rear left three-quarter view: the tailgate with the ram's head, the rear number plate, the tow
> hitch with the flagpole mount, the glowing tail lights and the left side with the 'moto24.ro' lettering are visible.
> The truck drives away toward the upper left, fills about 60% of the frame width and sits in the lower half of the
> frame; snow from the rear tires flies toward the camera; the flag streams back toward the camera across the upper
> right of the frame. Trees stand on both sides of the road; the headlights light the road ahead.

Scene block:

> Location: a straight forest road covered in packed snow in the Carpathian mountains, tall spruce trees heavy with
> snow, late afternoon under a low overcast sky, soft cool daylight, steady snowfall. Headlights and tail lights are
> on. The truck is really driving at about 60 km/h. Its wheels spin with rotational motion blur and snow is packed in
> the tire treads; the tires throw powder snow backwards, a low cloud of snow dust trails behind the truck, and fresh
> tire tracks lie in the snow behind it. Its suspension is working over the uneven snow: the body is slightly pitched
> and rolled and the wheels sit at slightly different heights in their arches. The tires press into the snow with
> correct contact and shadow.

Flag block, as used for front and side:

> The flag: a heavy-duty steel flagpole mount is plugged into the truck's tow hitch receiver at the rear and secured
> with a hitch pin. One single continuous black steel flagpole stands in its socket just behind the rear bumper and
> rises straight up to about three times the height of the truck; two thin steel stays brace it to the rear corners
> of the sled deck. From the pole flies one gigantic Romanian flag of heavy nylon, clipped to the pole along its blue
> edge, about one and a half times as long as the truck, streaming straight back in the airflow with real cloth folds
> and slight motion blur at its free end. The flag's design is the last reference image: exactly three equal vertical
> bands - blue next to the pole, yellow in the middle, red at the free end - no emblem, no coat of arms, no text.

Flag block for the rear view, after two results with the pole on the sled deck (the hitch must carry it):

> The flag is carried by the tow hitch, not by the sled deck. A heavy-duty steel flagpole mount is plugged into the
> truck's tow hitch receiver under the number plate and secured with a hitch pin: a short square steel bar pointing
> straight back from the hitch, ending in an upright steel socket about forty centimetres behind the bumper. One
> single continuous black steel flagpole stands in that socket - its lower end is clearly seen inside the socket,
> below bumper height - and rises straight up behind the tailgate, in front of the tailgate from the camera's view,
> between the ram's head and the right tail light, past the rear ends of the snowmobiles, to about three times the
> height of the truck. Nothing is mounted on the sled deck except the two snowmobiles; there is no second pole and no
> empty socket. (then the flag sentences as above, "streaming straight back toward the camera")

Realism block:

> It must look like an unedited frame of real camera footage: natural colors, realistic exposure, correct
> perspective, motion blur on the trees and the road surface while the truck is sharp, fine sensor grain. No CGI
> look, no illustration look, no glow. No people, no other vehicles, no added text, no watermark, no border.
> Vertical 9:16.

Kept: front `A2`, side `B1`, rear `C3` (of four rear tries: two had the pole on the deck, one ended it at the bumper
beside an empty socket).

## Video drafts

`seedance_2_5`, `omni_reference`, start image = the still at 1080x1920, 5 s, `draft: true`, no audio, 15 credits each.
Jobs: front `51087005-fc6e-4a48-89ab-c2c67eb91cc9` (with three of the truck photos as extra references), side
`705e2fd8-2ac3-4d01-bdca-d0cc8f3aa33a`, rear `400ac583-ffa4-405e-934c-f1131c7f67ea`. Finalizing at 1080p: 80 credits
each, not run (needs his yes).

Each prompt: one camera sentence, then

> The drone matches the truck's speed, so the truck stays in the same place and at the same size in the frame for the
> whole shot, while the drone drifts very slightly sideways around it, so the truck's perspective changes a little and
> it reads as a solid three-dimensional vehicle.
>
> The truck drives at a steady 60 km/h along an uneven, snow-packed forest road. Its suspension is clearly working:
> the wheels travel up and down in their arches over bumps and ruts, the body pitches and rolls a little and settles
> again, the snowmobiles on the deck move with the body, and the flagpole sways slightly. The wheels rotate fast in
> the correct direction, snow is packed in the treads, each tire throws powder snow backwards and a low snow cloud
> trails behind the truck. (trees, snow surface, snowflakes, lights)
>
> The giant Romanian flag is heavy nylon in a 60 km/h airflow: it streams straight back and snaps and ripples hard,
> with waves travelling from the pole to the free end, never hanging limp, always three vertical bands: blue at the
> pole, yellow in the middle, red at the free end.
>
> The truck stays exactly the truck of the first frame: (its marks), all sharp and stable, no morphing, no flicker,
> no changing text. Photorealistic, natural colors, real-time speed, no slow motion, no added text, no people.

## Cut

Song: "România mea" (Costi, Cream & Minodora feat. Diana Bucsa), 210.9 s. Tempo from two public previews: 0.43 s a
beat, 140 BPM. Each angle is two bars (3.43 s): front, side, rear = 10.29 s at 24 fps, cuts at 3.417 s and 6.875 s
(the grid says 3.429 and 6.857). Windows used from the 5 s drafts: frames 34-116, 34-117, 38-120. The song goes on in
the app from 0:40.

Measured on the side draft: body against wheels 3.8 px at 480p (about 6 to 7 cm on the truck), nose against tail 3 px.

# Third approach, same day: sunny, sharp stills, Kling 4.0, one set of directions, 60 seconds

Chris, in order: the rear view is distorted and not running straight; the flag must rise from the hitch in the middle;
plates, sleds and proportions must match his pictures; the truck must roll, not drift; the flag must stream the same
way in every shot; all shots on a sunny day; the side view wider with the flag behind the truck; trees and movement
must look real; then "ok, lets go", "we need to create a 60 second video", and "we need a speed of 50 kmh on all
videos, the truck should have a natural suspension movement on a ruged road, it is driving to slow, give the same
directions for each shot, the camera movements are to steady ... we need a bit of movement to make it look real".

## Stills (GPT Image 2.6, quality max, 2k, 9:16, 7 credits each)

References for every still: the four truck crops, the flag design, and from the fourth still on the three approved
hero stills ("frames from this same drive"). Blocks: opening line, references, truck (with its true proportions:
5.9 m long, 2.08 m wide, 2.0 m high, wheelbase a little over four tire diameters, plates spelled out), camera, light
(clear sunny winter day, low sun from the truck's front left, no snowfall), flag (one pole on the hitch on the centre
line, flag streaming straight back along the truck's axis), sharpness (very fast shutter, nothing blurred).

| Key | Camera | Kept |
|---|---|---|
| F | front, 8 degrees left of the axis, 18 m, 70 mm | `results5/F.png`, widened 5% |
| S | flat side elevation from 40 m, 85 mm, truck 36% of the width, whole flag in frame | `results5/S.png` |
| R | rear, 12 degrees left of the axis, 18 m, 70 mm | `results5/R.png` |
| H | high and far to the left, valley and mountains, truck a fifth of the width | `results6/H_wide.png` |
| A | high behind (8 m up, 25 m back), looking down 20 degrees | `results6/A_high.png` |
| B | front left wheel, hub height, 3 m, 50 mm | `results6/B_wheel.png` |
| D | very low behind the bumper, 5 m, 35 mm | `results6/D_rearlow.png` |
| E | side elevation of the rear half, 9 m, 85 mm | `results6/E_sideclose.png` |
| Fl | very low ahead, 7 m, 50 mm | `results6/F_frontlow.png` |
| C | the flag alone against the sky, from its left | `results6/C_flag.png` |

Dropped: a sled close-up from the rear quarter, which came out lettered "moto4.ro".

## Video (Kling 4.0, image-to-video, 1080p, 5 s, 18.75 credits each)

First paragraph per shot: where the camera is and which way the scenery moves (for a side shot: "The spruce forest
behind it rushes past from left to right - each tree crosses the whole frame in about one and a half seconds"; along
the road: "about two trees pass on each side every second"). Then the same blocks in every shot:

> Speed: 50 km/h, clearly fast: the truck covers two of its own lengths every second and the surroundings rush past
> quickly, with light natural motion blur only on what is closest to the camera. Real-time speed, never slow motion.
>
> Road and suspension: a rough, rutted forest track under packed snow, with bumps, dips and frozen ruts. The truck's
> suspension works visibly all the time: each wheel jumps up and down in its arch over the bumps, the body bounces,
> pitches and rolls a few centimetres and settles, the snowmobiles on the deck shake with it and the flagpole whips
> after each bump. The wheels spin fast in the forward direction; the tires throw powder snow and ice chips backwards
> and a snow cloud trails behind the truck.
>
> Direction: the truck rolls straight ahead along the road, in the direction it faces, following the tire tracks. No
> sliding sideways, no drifting, no fishtailing, no steering.
>
> Camera: real drone chase footage, not a locked or perfectly stabilised shot. The drone holds its distance and
> position to the truck, so the truck stays the same size and in the same part of the frame from the first frame to
> the last, while the camera floats naturally: small bobs up and down, slight sway and tilt, little shakes as the
> truck hits bumps. No cuts, no zoom, no orbit, never falling behind, never closing in.
>
> Flag: the giant Romanian flag whips and snaps hard in the 50 km/h airflow, streaming straight back behind the
> truck, opposite to its direction of travel; fast waves run along the cloth from the pole to the free end.
>
> Look: the truck keeps exactly the look of the first frame: same proportions, dark gray paint, the same wrap,
> lettering and number plate, the two snowmobiles straight on the deck. Nothing morphs, stretches or flickers; all
> text stays stable. Photorealistic, natural colors, a clear sunny winter day.

Measured (`cut3.py check`, 121 frames each): side hero: speed about 40 to 45 km/h (25 to 30 on the first render;
both figures are 40% too high, see "Speed, corrected" at the end),
truck size within 2%. Rear hero: the truck ends 23% smaller (50% on the render that told the drone to hold its
distance); stable from second 3 on. Front hero: slides to the middle in the first 1.5 s, then holds. High rear -12%,
front low -22%, rear low -49%. Rear with first and last frame pinned to the same still: within 0.3%, loops, no bounce.

## Cut

`plan60.json` and `cut60.py`: 35 shots over 36 bars at 140 BPM = 61.7 s, 24 fps, every piece of footage used once.
The straight-line trend of the truck's position and size is taken out of each piece (`cut3.steady`: at most 1.12x
enlargement at a piece's start, 1.30x on any frame); the drone's float and the suspension's bounce stay.

## Second cut (the one delivered)

The first cut passed the technical checks (1,481 frames, all 34 cuts on the grid) and still had three faults that only
showed on a first-and-last-frame sheet of every shot:

- wheel take 2, frames 47 to 67: the wheel hangs over a dark strip of bare road. Replaced by a half bar of the spare
  front take (`video6/F.mp4` from frame 77, its steadiest stretch: 1.4% sideways, 0.8% size change).
- wheel take 2, frames 27 to 47: the truck climbs a snow ridge. Shortened to its first half bar; the other half bar is
  the opening of the rear hero (`video6/R.mp4` from frame 6).
- side close-ups, both takes: a red flag corner next to the pole (the flag is blue there), reaching 119 px down from
  the top. Cropped out by enlarging 7.5% about the bottom left corner.

Speed, measured on the two side takes: about 40 to 45 km/h and about 50 to 60 km/h (40% too high, see "Speed,
corrected" at the end). Not measured on the shots along the road.

## Third cut: same shot list, stabilised by trend only

The second cut was stopped before it finished. `cut3.steady` smoothed the truck's position over half a second and so
removed the drone float Chris had asked for on every hero shot (side hero in the first cut: 0.9% sideways and 1.0%
up-and-down over 2.6 s, a locked shot). It now removes only the straight-line trend over each piece. Tested on five
pieces: a rear-low piece that shrank 21.6% holds within 1%, the side hero keeps 1.7% of float, no edge shows.

The clips' own sound (engine and wind rumble by measurement, no speech) is not in the file.

## Fourth cut (the one delivered, `out/romania-mea-60s.mp4`)

The third cut still had the first wheel take's lifted wheel (frames 55 to 78: the wheel hangs over bare brown ground)
at 0:36 and at the start of the later wheel shot. Shot 19 is now a half bar of the spare front take (from frame 98)
and shot 30 uses the wheel take from frame 80. 36 shots, 36 bars, 1,481 frames at 24 fps, 61.71 s, 71.8 MB at CRF 23;
all 35 cuts detected on the planned grid. Sixteen pieces were stabilised, each with its whole trend removed; the
largest enlargement on any frame is 1.29x (a rear-low piece).

## His revision of the delivered cut, and the cuts after it

Chris: "Cut out the close-up on the wheels. I don't like them." "cut out the shot where the snowmobiles are moving,
like the tracks of the snowmobiles are spinning." "The first shot should be the one from the side. That's really
good. So the Romanian flag, the first Romanian flag, you cut out." And about the silent file: "why we don't have sound
in it, the song that they wanted", then "I just put it from Instagram Music."

- The spinning tracks were found by measuring: optical flow inside the sled area of seven candidate clips, minus the
  area's own median. Only the rear shot rendered with pinned first and last frame (`video7/Rloop.mp4`) lit up at both
  track ends; three neighbouring frames at full size confirmed the smear. It was in the cut twice.
- `plan_trim.json` (sent as an interim, `out/romania-mea-50s-no-wheels.mp4`): no wheel close-ups, no pinned rear
  shot, opening on the side hero for two bars. 30 shots, 29.5 bars, 50.6 s.
- Three more takes with the same directions plus one sentence ("The snowmobiles are strapped-down cargo: their
  tracks and skis do not turn or move", and "the wheels ... stay on the ground"): side hero take 3 (job `6f85cc05`),
  rear hero take 3 (`83258bbb`), valley take 2 (`d5d2e83b`, with "keeps running through the same dense spruce
  forest for the whole shot"). 18.75 credits each. Side take 3 measures about 45 to 50 km/h (40% too high, see
  "Speed, corrected"); the rear take's tracks
  stand still; lettering and plate read correctly on single frames.
- `plan60.json` now: 36 shots, 36 bars, 61.7 s, with those three takes filling the 6.5 bars that were cut.

`song.py` puts a song file under a cut on the beat (tested on the two store previews: 140.01 and 139.99 BPM, so the
140 BPM grid fits; -13.9 LUFS). Not used: he added the song in Instagram.

## No front shots (his second revision), 60.0 s

Chris, about `out/romania-mea-60s-v2.mp4`: "Remove the shot from the front. I don't like it. Like everywhere it is,
remove it." Two setups show the truck from the front: the low close one on the grille (`Fl`) and the wider one with
the flag behind (`F`, `F2`). Both went: six pieces, 5 bars, 8.6 s.

- `plan_nofront.json` (sent first, `out/romania-mea-53s-no-front.mp4`): 30 shots, 31 bars, 53.1 s.
- Two more takes of setups he kept, same directions block, 18.75 credits each:
  - side hero take 4 (`video10/S4.mp4`, job `b9c38698`). Frames 14 to 36: the truck jumps, all four wheels off the
    ground, and lands nose down. Not used. Frames 47 to 120 are clean: 1.5 bars.
  - side close-up take 3 (`video10/E3.mp4`, job `0fb11b40`), with one more sentence ("The flag is out of the
    picture, above the frame: the pole leaves the frame at the top and nothing comes into the frame from above").
    It did not help: a black and red cloth corner hangs in at the top right from frame 12 to 56, down to 104 px
    (cropped with the same 7.5% enlargement as the other two takes; checked on every frame). The camera closes in by
    18% over the take, and after about frame 85 the second snowmobile disappears behind the first. Aligned on the
    lettering, the near snowmobile stays where it is on the deck. Frames 6 to 85 are clean: 1.5 bars.
- `plan60.json` now (sent, `out/romania-mea-60s-v3.mp4`): 33 shots, 35 bars, 1,440 frames, 60.00 s, 65.5 MB at
  CRF 23, all 32 cuts on the grid. 35 bars at 140 BPM is exactly 60 s; the clean frames of the two takes plus the
  unused bar of valley take 2 fill exactly the four bars that were missing. The closing shot runs 2.5 bars instead
  of 2, so the last cut falls on beat 3 of a bar.

`take.py` does the look at a new take in one command: a sheet of eight frames, a heat map of what moves against the
truck, crops at full size, and on a side shot the speed.

## Speed, corrected

The speeds above were worked out with the truck's length on screen set to 390 px ("about 36% of the width"), by eye.
Measured on frame 0 of the side still with a ruler drawn over it, bumper to bumper without the pole, it is 545 px
(50.5% of the width). Every speed noted before this section is therefore 40% too high.

`take.py --side 0.505` on the four side takes, as two bounds (the trees behind the truck are further from the camera
than the truck and give too little; the snow in front of it is nearer and gives too much):

| take | trees behind | snow in front |
|---|---|---|
| `video6/S.mp4` (the opening shot, "That's really good") | 21 km/h | 38 km/h |
| `video8/S2.mp4` | not readable | 64 km/h |
| `video9/S3.mp4` | 21 km/h | 49 km/h |
| `video10/S4.mp4` | 30 km/h | 61 km/h |

So the side takes run somewhere around 30 to 45 km/h, not at the 50 he asked for, and the opening shot is the
slowest of them. Where inside the bounds the truth lies is an estimate, not a measurement. He was told.
