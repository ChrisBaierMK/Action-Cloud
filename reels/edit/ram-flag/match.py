#!/usr/bin/env python3
"""Find the source frame behind each reference picture Chris sent of the truck.

    python3 edit/ram-flag/match.py <folder with his pictures>     (run from reels/)

His pictures are phone screenshots (about 920 px wide). The clips they come from are 4K, so the same frame taken from
the clip has more than twice the detail on every logo. For each picture this finds the clip and frame with the most
matching points, and the scale and offset between the two, and writes work/match.json.
Needs work/small/<clip>/NNNN.jpg (every frame at 540x960, written by the ffmpeg line in build notes).
"""
import glob, json, sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "edit" / "ram-flag" / "work"
CLIPS = ["1281", "1283", "1286", "1287"]
orb = cv2.ORB_create(3000)
bf = cv2.BFMatcher(cv2.NORM_HAMMING)


def content(img):
    """The picture without the black bars a phone screenshot has above and below."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    rows = np.where(g.mean(axis=1) > 12)[0]
    cols = np.where(g.mean(axis=0) > 12)[0]
    return img[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1], (int(cols[0]), int(rows[0]))


def feats(gray):
    return orb.detectAndCompute(gray, None)


def score(fa, fb):
    (ka, da), (kb, db) = fa, fb
    if da is None or db is None or len(ka) < 20 or len(kb) < 20:
        return 0, None
    good = [m for m, n in (p for p in bf.knnMatch(da, db, k=2) if len(p) == 2) if m.distance < 0.75 * n.distance]
    if len(good) < 12:
        return 0, None
    a = np.float32([ka[m.queryIdx].pt for m in good])
    b = np.float32([kb[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=2.5)
    return (int(inl.sum()), M) if M is not None else (0, None)


def main():
    pics = sorted(glob.glob(sys.argv[1] + "/*"))
    frames = {c: sorted(glob.glob(str(W / "small" / c / "*.jpg"))) for c in CLIPS}
    cache = {}

    def frame_feats(path):
        if path not in cache:
            cache[path] = feats(cv2.imread(path, cv2.IMREAD_GRAYSCALE))
        return cache[path]

    out = {}
    for p in pics:
        img, off = content(cv2.imread(p))
        h, w = img.shape[:2]
        small = cv2.resize(img, (round(w * 960 / h), 960), interpolation=cv2.INTER_AREA)
        fp = feats(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY))
        best = (0, None, None, None)
        for c in CLIPS:
            for i in range(0, len(frames[c]), 4):
                s, M = score(fp, frame_feats(frames[c][i]))
                if s > best[0]:
                    best = (s, c, i, M)
        s, c, i, M = best
        for j in range(max(0, i - 4), min(len(frames[c]), i + 5)):
            s2, M2 = score(fp, frame_feats(frames[c][j]))
            if s2 > s:
                s, i, M = s2, j, M2
        scale = float(np.hypot(M[0, 0], M[1, 0]))
        out[Path(p).name] = {"clip": c, "frame": i + 1, "of": len(frames[c]), "inliers": s, "content_px": [w, h], "bars_offset": off,
                             # picture (at 960 high) -> small frame (540x960): x' = scale*x + tx
                             "scale": round(scale, 4), "tx": round(float(M[0, 2]), 2), "ty": round(float(M[1, 2]), 2),
                             "rot_deg": round(float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), 3)}
        print(Path(p).name, out[Path(p).name])
    (W / "match.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
