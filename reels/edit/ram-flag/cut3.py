#!/usr/bin/env python3
"""Check the generated shots for sideways drift, steady them on the truck, and cut them on the song's bars.

    python3 edit/ram-flag/cut3.py check <clip.mp4> <x0,y0,x1,y1>            # truck box in frame 0, as shares of the frame
    python3 edit/ram-flag/cut3.py cut <out.mp4> <clip>:<box>[:<first frame>] ...   # shots in order

Chris's rule: the truck holds its place in the frame and rolls straight; it never slides toward a side. A generated
shot can still let the truck wander slowly. This follows the truck through each shot, reports how far it wandered, and
removes only the straight-line trend of that wander over a piece: a steady slide, a truck that steadily drives off.
The float of the drone and the bounce of the suspension stay (he asked for both). The frame is enlarged just enough
to hide the edges that the correction uncovers.

Each shot is two bars of the song: 140 BPM, 4 beats to the bar, 3.43 s. The song is added in the app from 0:40.
"""
import json, subprocess, sys
from pathlib import Path

import cv2
import numpy as np

BPM, BARS = 140.0, 2
MAX_ZOOM = 1.12   # the most the picture is enlarged at a piece's first frame
MAX_TOTAL = 1.30  # the most any frame is enlarged (a truck that shrinks is enlarged more as the piece goes on)


def probe(path):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                                   "stream=width,height,r_frame_rate,nb_read_frames", "-of", "json", str(path)],
                                  capture_output=True, text=True, check=True).stdout)["streams"][0]
    n, d = j["r_frame_rate"].split("/")
    return int(j["width"]), int(j["height"]), float(n) / float(d), int(j["nb_read_frames"])


def read(path):
    cap = cv2.VideoCapture(str(path))
    out = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        out.append(f)
    return out


def follow(frames, box):
    """Where the truck is in every frame, against frame 0: shift in pixels, size change, turn in degrees."""
    h, w = frames[0].shape[:2]
    k = 480 / w                                                  # follow on a small copy: faster and less noise
    small = [cv2.cvtColor(cv2.resize(f, (480, round(h * k)), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for f in frames]
    sh, sw = small[0].shape
    x0, y0, x1, y1 = round(box[0] * sw), round(box[1] * sh), round(box[2] * sw), round(box[3] * sh)
    mask = np.zeros((sh, sw), np.uint8)
    mask[y0:y1, x0:x1] = 255
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    M = np.eye(2, 3, dtype=np.float32)
    rows = []
    for f in small:
        try:
            cc, M = cv2.findTransformECC(small[0], f, M, cv2.MOTION_AFFINE,
                                         (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5), mask, 5)
        except cv2.error:
            cc = 0.0
        px, py = M[0, 0] * cx + M[0, 1] * cy + M[0, 2], M[1, 0] * cx + M[1, 1] * cy + M[1, 2]
        scale = float(np.sqrt(abs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])))
        rows.append(((px - cx) / k, (py - cy) / k, scale, float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), float(cc)))
    return np.array(rows), (cx / k, cy / k)


def smooth(v, sigma):
    r = int(3 * sigma)
    kern = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    kern /= kern.sum()
    return np.convolve(np.pad(v, r, mode="edge"), kern, mode="valid")


def report(t, w, h, box):
    tw, th = (box[2] - box[0]) * w, (box[3] - box[1]) * h
    return {"frames": len(t),
            "sideways_pct_of_truck_width": round(100 * float(t[:, 0].max() - t[:, 0].min()) / tw, 1),
            "up_down_pct_of_truck_height": round(100 * float(t[:, 1].max() - t[:, 1].min()) / th, 1),
            "size_change_pct": [round(100 * float(t[:, 2].min() - 1), 1), round(100 * float(t[:, 2].max() - 1), 1)],
            "turn_deg": [round(float(t[:, 3].min()), 2), round(float(t[:, 3].max()), 2)],
            "fit_min": round(float(t[:, 4].min()), 2)}


def _plan(sx, sy, ss, centre, w, h):
    """Smallest base enlargement that hides every edge, and the largest enlargement any frame then gets."""
    cx, cy = centre
    req = np.ones(len(sx))
    for d, c, full in ((sx, cx, w), (sy, cy, h)):
        with np.errstate(divide="ignore", invalid="ignore"):
            neg = np.where(d < 0, c / np.maximum(c + d, 1e-6), 1.0)                 # truck moved back from the low edge
            pos = np.where(d > 0, (full - c) / np.maximum(full - c - d, 1e-6), 1.0)  # ... from the high edge
        req = np.maximum(req, np.maximum(neg, pos))
    base = float(max(1.0, (req * np.exp(ss)).max()))   # frame i is enlarged by base / exp(ss[i]) and must reach req[i]
    return base, float((base / np.exp(ss)).max())


def steady(frames, t, centre, fps):
    """Take the steady slide and the steady size change of the truck out of a piece. Float and bounce stay.

    Chris wants both: a truck that holds its place and does not drive off, and a camera that moves a little like a
    real drone. So only the straight-line trend over the piece is removed (position and size), not everything slow:
    an earlier version smoothed over half a second and locked the truck like a tripod shot. The picture is enlarged
    about the truck's centre: by MAX_ZOOM at most at the start, by MAX_TOTAL at most on any frame; beyond that only
    the share of the trend that fits is removed. No frame shows an edge.
    """
    h, w = frames[0].shape[:2]
    j = np.arange(len(t), dtype=np.float64)

    def trend(v):
        if len(v) < 5:
            return np.zeros(len(v))
        # a median over five frames first: the follower sometimes jumps for a single frame
        vm = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(v, 2, mode="edge"), 5), axis=1)
        return np.polyfit(j, vm, 1)[0] * j

    sx, sy, ss = trend(t[:, 0]), trend(t[:, 1]), trend(np.log(t[:, 2]))
    need, need_total = _plan(sx, sy, ss, centre, w, h)
    lo, hi = 0.0, 1.0
    if need > MAX_ZOOM or need_total > MAX_TOTAL:      # find the largest share of the trend that fits
        for _ in range(30):
            a = (lo + hi) / 2
            b, tot = _plan(sx * a, sy * a, ss * a, centre, w, h)
            lo, hi = (a, hi) if (b <= MAX_ZOOM and tot <= MAX_TOTAL) else (lo, a)
        sx, sy, ss = sx * lo, sy * lo, ss * lo
    else:
        lo = 1.0
    zoom, total = _plan(sx, sy, ss, centre, w, h)
    out = [cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
           for f, M in zip(frames, _matrices(sx, sy, ss, zoom, centre))]
    return out, {"zoom": round(zoom, 3), "zoom_needed": round(need, 3), "largest_enlargement": round(total, 3),
                 "share_of_trend_removed": round(lo, 2)}


def _matrices(sx, sy, ss, zoom, centre):
    """Per frame: scale about the truck's centre, then shift the truck back onto its trend-free place."""
    cx, cy = centre
    out = []
    for i in range(len(sx)):
        s = zoom / float(np.exp(ss[i]))
        out.append(np.float32([[s, 0, cx - s * (cx + sx[i])], [0, s, cy - s * (cy + sy[i])]]))
    return out


def parse(spec):
    p = spec.split(":")
    return p[0], [float(v) for v in p[1].split(",")], (int(p[2]) if len(p) > 2 else None)


def main():
    if sys.argv[1] == "check":
        path, box = sys.argv[2], [float(v) for v in sys.argv[3].split(",")]
        w, h, fps, n = probe(path)
        t, _ = follow(read(path), box)
        print(json.dumps({"clip": path, "size": [w, h], "fps": fps, **report(t, w, h, box)}))
        return
    dst, shots = sys.argv[2], [parse(s) for s in sys.argv[3:]]
    w, h, fps, _ = probe(shots[0][0])
    edges = [round(i * BARS * 4 * 60 / BPM * fps) for i in range(len(shots) + 1)]
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                            "-r", f"{fps}", "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                            "-shortest", "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], stdin=subprocess.PIPE)
    log = []
    for i, (path, box, first) in enumerate(shots):
        frames = read(path)
        need = edges[i + 1] - edges[i]
        t, centre = follow(frames, box)
        if first is None:   # the stretch where the truck wanders least, never the first 6 frames (shots settle there)
            cand = range(6, len(frames) - need + 1)
            first = min(cand, key=lambda a: (t[a:a + need, 0].max() - t[a:a + need, 0].min()) + (t[a:a + need, 1].max() - t[a:a + need, 1].min()))
        if first + need > len(frames):
            sys.exit(f"{path}: needs {need} frames from frame {first}, has {len(frames)}")
        part, tp = frames[first:first + need], t[first:first + need].copy()
        tp[:, 0] -= tp[0, 0]
        tp[:, 1] -= tp[0, 1]
        tp[:, 2] /= tp[0, 2]
        before = report(tp, w, h, box)
        part, z = steady(part, tp, (centre[0] + t[first, 0], centre[1] + t[first, 1]), fps)
        box2 = [box[0] + t[first, 0] / w, box[1] + t[first, 1] / h, box[2] + t[first, 0] / w, box[3] + t[first, 1] / h]
        after = report(follow(part, [float(np.clip(v, 0, 1)) for v in box2])[0], w, h, box)
        for f in part:
            enc.stdin.write(f.tobytes())
        log.append({"clip": Path(path).name, "from_frame": first, "frames": need, "out_start_s": round(edges[i] / fps, 3),
                    "before": before, "after": after, **z, "usable": z["share_of_trend_removed"] >= 0.99})
    enc.stdin.close()
    enc.wait()
    Path(dst).with_suffix(".cut.json").write_text(json.dumps({"fps": fps, "bpm": BPM, "bars_per_shot": BARS, "shots": log}, indent=1))
    for s in log:
        print(json.dumps(s))
    print(f"{dst}: {edges[-1]} frames, {edges[-1] / fps:.2f} s, cuts at {[round(e / fps, 3) for e in edges[1:-1]]} s")


if __name__ == "__main__":
    main()
