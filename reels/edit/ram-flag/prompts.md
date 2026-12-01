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
