#!/usr/bin/env python3
"""Lay the truck's own pixels back over every frame of the generated video.

    python3 edit/ram-flag/lock.py <video> <lock .npz from compose.py finish> <out.mp4> [--check]

A video model redraws the truck on every frame, and small lettering drifts. This follows the truck through the video
(where it sits in each frame, how big, how tilted) and lays the photo's pixels over the model's truck there, exactly as
compose.py does for the still:
  - wheels, the tow hitch and the flagpole stay the model's (they must move), and move with the truck;
  - snow that passes in front of the truck stays (far brighter than the truck at that point, and colorless);
  - the model's whole frame is brought to the truck's tone, not the truck to the frame.
If the truck cannot be followed in a frame (the match is poor), that frame keeps the model's truck and is counted.
"""
import json, subprocess, sys
from pathlib import Path

import cv2
import numpy as np


def probe(path):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,r_frame_rate,nb_frames", "-of", "json", str(path)],
                                  capture_output=True, text=True, check=True).stdout)["streams"][0]
    n, d = j["r_frame_rate"].split("/")
    return int(j["width"]), int(j["height"]), float(n) / float(d)


def frames(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         stdout=subprocess.PIPE)
    while True:
        buf = p.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    p.wait()


def main():
    video, lock, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    vw, vh, fps = probe(video)
    L = np.load(lock)
    size = (vw, vh)
    truck = cv2.resize(L["truck"], size, interpolation=cv2.INTER_AREA)
    mask = cv2.resize(L["mask"], size, interpolation=cv2.INTER_AREA)
    parts = cv2.resize(L["parts"], size, interpolation=cv2.INTER_AREA)
    keep = cv2.resize(L["keep"], size, interpolation=cv2.INTER_AREA)
    k = vw / L["truck"].shape[1]                                   # sizes below were set for a 1440-wide picture
    body = cv2.erode(((mask > 250) & (parts < 5) & (keep < 5)).astype(np.uint8), np.ones((max(3, round(9 * k)) | 1,) * 2, np.uint8))
    tg = cv2.cvtColor(truck, cv2.COLOR_BGR2GRAY)
    orb = cv2.ORB_create(4000)
    k0, d0 = orb.detectAndCompute(tg, (mask > 200).astype(np.uint8) * 255)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    ys = np.where(mask > 128)[0]
    top, bottom = ys.min(), ys.max()

    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{vw}x{vh}",
                            "-r", f"{fps}", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", str(dst)], stdin=subprocess.PIPE)
    M = np.float32([[1, 0, 0], [0, 1, 0]])
    tone = None
    log = []
    for n, f in enumerate(frames(video, vw, vh)):
        fg = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        # 1. where is the truck in this frame? points first, then a fine fit on the picture itself
        kb, db = orb.detectAndCompute(fg, None)
        ok, n_in = False, 0
        if db is not None and len(kb) > 30:
            good = [a for a, b in (p for p in bf.knnMatch(d0, db, k=2) if len(p) == 2) if a.distance < 0.75 * b.distance]
            if len(good) >= 20:
                A = np.float32([k0[a.queryIdx].pt for a in good])
                B = np.float32([kb[a.trainIdx].pt for a in good])
                Mi, inl = cv2.estimateAffine2D(A, B, method=cv2.RANSAC, ransacReprojThreshold=2.0 * max(k, 0.5))
                if Mi is not None and inl.sum() >= 15:
                    n_in, ok = int(inl.sum()), True
        cand = Mi.astype(np.float32) if ok else M.copy()
        try:  # ECC: slide and stretch our truck until it lies exactly on the model's truck
            cc, cand = cv2.findTransformECC(tg, fg, cand, cv2.MOTION_AFFINE,
                                            (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), body * 255, 5)
        except cv2.error:
            cc = 0.0
        sx, sy = float(np.hypot(cand[0, 0], cand[1, 0])), float(np.hypot(cand[0, 1], cand[1, 1]))
        sane = 0.8 < sx < 1.25 and 0.8 < sy < 1.25 and abs(sx / sy - 1) < 0.08
        good_frame = cc > 0.55 and sane
        if good_frame:
            M = cand
        t = cv2.warpAffine(truck, M, size, flags=cv2.INTER_LANCZOS4)
        m = cv2.warpAffine(mask, M, size, flags=cv2.INTER_LINEAR)
        mp = cv2.warpAffine(parts, M, size, flags=cv2.INTER_LINEAR)
        kp = cv2.warpAffine(keep, M, size, flags=cv2.INTER_LINEAR)
        bd = cv2.warpAffine(body, M, size, flags=cv2.INTER_NEAREST) > 0

        # 2. tone of the model's frame brought to the truck (smoothed over time so the picture does not pump)
        ob, tb = cv2.GaussianBlur(f, (0, 0), 3 * k), cv2.GaussianBlur(t, (0, 0), 3 * k)
        cur = []
        for c in range(3):
            x, y = ob[..., c][bd].astype(np.float64), tb[..., c][bd].astype(np.float64)
            w = np.ones_like(x)
            for _ in range(6):
                a, b = np.linalg.lstsq(np.stack([x, np.ones_like(x)], 1) * w[:, None], y * w, rcond=None)[0]
                w = 1 / np.maximum(1, np.abs(a * x + b - y) / 8.0)
            cur.append((a, b))
        cur = np.array(cur)
        tone = cur if tone is None else 0.85 * tone + 0.15 * cur
        f2 = np.clip(f.astype(np.float32) * tone[:, 0] + tone[:, 1], 0, 255).astype(np.uint8)

        # 3. snow in front stays; then the photo's pixels
        Lo, Lt = cv2.cvtColor(f2, cv2.COLOR_BGR2GRAY).astype(np.float32), cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32)
        mx, mn = f2.max(axis=2).astype(np.float32), f2.min(axis=2).astype(np.float32)
        sat = (mx - mn) / np.maximum(mx, 1)
        snow = np.clip((Lo - Lt - 30) / 40, 0, 1) * np.clip((0.40 - sat) / 0.15, 0, 1)
        decal = cv2.dilate((Lt > 140).astype(np.uint8), np.ones((max(3, round(13 * k)) | 1,) * 2, np.uint8)).astype(np.float32)
        snow = cv2.GaussianBlur(snow * (1 - decal), (0, 0), max(0.6, 0.8 * k))
        yy = np.where(m > 128)[0]
        tp, bt = (yy.min(), yy.max()) if len(yy) else (top, bottom)
        fade = np.clip((bt - np.arange(vh)) / (0.03 * (bt - tp)), 0, 1)
        alpha = (cv2.GaussianBlur(m, (0, 0), max(0.8, 1.6 * k)).astype(np.float32) / 255) * fade[:, None]
        alpha *= 1 - cv2.GaussianBlur(cv2.dilate(mp, np.ones((max(3, round(7 * k)) | 1,) * 2, np.uint8)), (0, 0), max(1.0, 2.5 * k)).astype(np.float32) / 255
        alpha *= 1 - cv2.GaussianBlur(kp, (0, 0), max(0.8, 1.5 * k)).astype(np.float32) / 255
        alpha *= 1 - snow
        if not good_frame:
            alpha *= 0
        out = (t * alpha[..., None] + f2 * (1 - alpha[..., None])).astype(np.uint8)
        enc.stdin.write(out.tobytes())
        log.append({"frame": n, "points": n_in, "fit": round(float(cc), 3), "locked": bool(good_frame),
                    "dx": round(float(M[0, 2]), 2), "dy": round(float(M[1, 2]), 2), "scale": round((sx + sy) / 2, 4)})
    enc.stdin.close()
    enc.wait()
    locked = sum(x["locked"] for x in log)
    Path(dst).with_suffix(".lock.json").write_text(json.dumps(log))
    fits = [x["fit"] for x in log]
    print(json.dumps({"frames": len(log), "locked": locked, "fit_min": min(fits), "fit_median": float(np.median(fits)),
                      "truck_drift_px": [round(max(abs(x["dx"]) for x in log), 1), round(max(abs(x["dy"]) for x in log), 1)],
                      "scale_range": [min(x["scale"] for x in log), max(x["scale"] for x in log)]}))


if __name__ == "__main__":
    main()
