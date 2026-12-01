#!/usr/bin/env python3
"""Look at one generated take before it goes into a cut.

    python3 edit/ram-flag/take.py <clip.mp4> [--box x0,y0,x1,y1] [--side 0.50] [--crop x0,y0,x1,y1 ...]     (run from reels/)

Writes into work/checks/, named after the clip's folder and file:
    <name>.sheet.jpg    eight frames from the first to the last, a third of full size
    <name>.heat.jpg     what moves against the truck, inside the box (or the whole frame): bright = moves. Wheels and
                        the flag may be bright. A snowmobile track or ski may not: it is cargo.
    <name>.crop<i>.jpg  each --crop region at full size on six frames (lettering, the plate, a corner of the frame)
Prints, with --box (the truck in frame 0, as shares of the frame), how far the truck wanders and how its size changes,
and with --side the speed. --side takes the truck's own length, bumper to bumper without the pole, as a share of the
frame's width in frame 0: measure it on the sheet, do not guess it (a wrong length is a wrong speed by the same
factor). The trees behind the truck move slower on screen than the truck drives and the snow in front of it faster,
so the two numbers are a lower and an upper bound, not a reading.
"""
import argparse, sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cut3

HERE = Path(__file__).resolve().parent
TRUCK_M = 5.9        # length of the crew-cab RAM 1500, bumper to bumper


def label(img, text):
    cv2.rectangle(img, (0, 0), (img.shape[1], 34), (0, 0, 0), -1)
    cv2.putText(img, text, (8, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (60, 230, 255), 2, cv2.LINE_AA)
    return img


def shift(a, b):
    """Horizontal shift of picture b against picture a, in pixels (phase correlation), and how sure it is."""
    win = cv2.createHanningWindow((a.shape[1], a.shape[0]), cv2.CV_32F)
    (dx, _), resp = cv2.phaseCorrelate(a.astype(np.float32), b.astype(np.float32), win)
    return dx, resp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("--box")
    ap.add_argument("--side", type=float)
    ap.add_argument("--crop", action="append", default=[])
    a = ap.parse_args()
    clip = Path(a.clip)
    frames = cut3.read(clip)
    n, (h, w) = len(frames), frames[0].shape[:2]
    out = HERE / "work" / "checks"
    out.mkdir(parents=True, exist_ok=True)
    name = f"{clip.parent.name}_{clip.stem}"
    box = [float(v) for v in a.box.split(",")] if a.box else None

    picks = [round(i * (n - 1) / 7) for i in range(8)]
    tiles = [label(cv2.resize(frames[j], (w // 3, h // 3), interpolation=cv2.INTER_AREA), f"frame {j}") for j in picks]
    cv2.imwrite(str(out / f"{name}.sheet.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])

    for i, c in enumerate(a.crop):
        x0, y0, x1, y1 = [float(v) for v in c.split(",")]
        px = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
        cs = [label(frames[j][px[1]:px[3], px[0]:px[2]].copy(), f"frame {j}") for j in [round(k * (n - 1) / 5) for k in range(6)]]
        cols = 3 if (px[2] - px[0]) * 6 > 3600 else 6
        rows = [np.hstack(cs[r:r + cols]) for r in range(0, 6, cols)]
        cv2.imwrite(str(out / f"{name}.crop{i + 1}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 92])

    # what moves against the truck: optical flow between frames two apart, minus the middle value of the region
    x0, y0, x1, y1 = (int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)) if box else (0, 0, w, h)
    gray = [cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY) for f in frames]
    acc, pairs = np.zeros(gray[0].shape, np.float32), 0
    for j in range(6, n - 3, 6):
        fl = cv2.calcOpticalFlowFarneback(gray[j], gray[j + 2], None, 0.5, 4, 25, 3, 7, 1.5, 0)
        fl -= np.median(fl.reshape(-1, 2), axis=0)
        acc += np.linalg.norm(fl, axis=2)
        pairs += 1
    acc /= max(pairs, 1)
    heat = cv2.applyColorMap(np.clip(acc / max(np.percentile(acc, 99.5), 1e-6) * 255, 0, 255).astype(np.uint8), cv2.COLORMAP_INFERNO)
    mid = frames[n // 2][y0:y1, x0:x1]
    cv2.imwrite(str(out / f"{name}.heat.jpg"), np.hstack([mid, cv2.addWeighted(mid, 0.35, heat, 0.65, 0)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(f"{name}: {n} frames, {w}x{h}; sheets in {out}")
    print(f"movement against the truck, pixels per two frames: middle {np.median(acc):.1f}, strongest 0.5 % {np.percentile(acc, 99.5):.1f}")

    if box:
        t, _ = cut3.follow(frames, box)
        print("truck:", cut3.report(t, w, h, box))
        if a.side:
            fps = cut3.probe(clip)[2]
            ppm = a.side * w / TRUCK_M
            g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
            strips = {"trees behind the truck": (max(0, y0 - int(0.20 * h)), max(8, y0 - int(0.02 * h))),
                      "snow in front of the truck": (min(h - 8, y1 + int(0.02 * h)), min(h, y1 + int(0.12 * h)))}
            for what, (sa, sb) in strips.items():
                v = []
                for j in range(6, n - 1):
                    dx, resp = shift(g[j][sa:sb], g[j + 1][sa:sb])
                    if resp > 0.05:
                        v.append(dx - (t[j + 1, 0] - t[j, 0]))
                if not v:
                    print(f"speed from the {what}: no reliable reading")
                    continue
                v = np.abs(np.array(v))
                kmh = v * fps / ppm * 3.6
                print(f"speed from the {what}: middle {np.median(kmh):.0f} km/h (quarter marks {np.percentile(kmh, 25):.0f} to "
                      f"{np.percentile(kmh, 75):.0f}), {len(v)} of {n - 7} frame pairs readable")


if __name__ == "__main__":
    main()
