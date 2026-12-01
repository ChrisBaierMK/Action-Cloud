#!/usr/bin/env python3
"""Base pictures of the truck and their cut-out masks, for the flag video.

    python3 edit/ram-flag/prep.py <folder with his pictures>      (run from reels/, after match.py)

F = front left three-quarter view: his picture 1 exactly as sent (its clip is not in sources/).
R = rear left three-quarter view: his picture 2, taken as the same frame from the 4K clip (IMG_1286) and brought to the
    colors of his screenshot with one measured color transform, so nothing is graded by eye.
Each base gets a mask of truck plus load (BiRefNet through rembg, run on a tight crop so edges are as fine as they get).
Writes work/base_<X>.png, work/matte_<X>.png and a check picture work/check_<X>.jpg.
"""
import glob, json, subprocess, sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "edit" / "ram-flag" / "work"
HLG = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,"
       "zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=rgb24")


def content(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    rows = np.where(g.mean(axis=1) > 12)[0]
    cols = np.where(g.mean(axis=0) > 12)[0]
    return img[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]


def frame_4k(clip, n):
    out = W / f"frame_{clip}_{n}.png"
    if not out.exists():
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(ROOT / "sources" / f"IMG_{clip}.mov"),
                        "-vf", f"select=eq(n\\,{n - 1}),{HLG}", "-frames:v", "1", str(out)], check=True)
    return cv2.imread(str(out))


def color_fit(src_big, ref_small):
    """One color transform that brings the 4K frame to the colors of his screenshot of the same frame.

    A cubic in the three channels (20 terms each): my tone mapping of the HDR clip came out much brighter than what his
    phone shows, and a plain 3x4 matrix left an error of 9 levels; the cubic leaves 2.4.
    """
    def terms(x):
        x = x / 255.0
        b, g, r_ = x[:, 0], x[:, 1], x[:, 2]
        return np.stack([b ** i * g ** j * r_ ** (d - i - j) for d in range(4) for i in range(d + 1) for j in range(d + 1 - i)], 1)

    h, w = ref_small.shape[:2]
    s = cv2.GaussianBlur(cv2.resize(src_big, (w, h), interpolation=cv2.INTER_AREA), (0, 0), 1.5).reshape(-1, 3).astype(np.float64)
    r = cv2.GaussianBlur(ref_small, (0, 0), 1.5).reshape(-1, 3).astype(np.float64)
    A = terms(s)
    M, *_ = np.linalg.lstsq(A, r, rcond=None)
    before = float(np.sqrt(((s - r) ** 2).mean()))
    after = float(np.sqrt(((A @ M - r) ** 2).mean()))
    fitted = np.empty_like(src_big)
    for y in range(0, src_big.shape[0], 256):  # in strips: the whole 4K frame at once needs over a gigabyte
        strip = src_big[y:y + 256]
        fitted[y:y + 256] = np.clip(terms(strip.reshape(-1, 3).astype(np.float64)) @ M, 0, 255).astype(np.uint8).reshape(strip.shape)
    return fitted, before, after, M


def matte(img, box):
    """Mask of the truck and its load. box = (x0, y0, x1, y1) crop that holds the truck with some margin."""
    from PIL import Image
    from rembg import new_session, remove
    x0, y0, x1, y1 = box
    crop = Image.fromarray(cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2RGB))
    m = np.array(remove(crop, session=matte.session or new_session("birefnet-general"), only_mask=True))
    full = np.zeros(img.shape[:2], np.uint8)
    full[y0:y1, x0:x1] = m
    return full


matte.session = None

# The cut-out tool lost the black snowmobile in picture 1 (dark sled against a dark shopfront). Traced by hand on a
# 2.4x zoom of the area starting at (560, 610): "body" = solid parts, "thin" = handlebars with background between them.
ZOOM = {"F": (560, 610, 2.4)}
HAND = {"F": [
    ("body", [(128, 358), (150, 315), (175, 285), (205, 255), (225, 225), (238, 185), (248, 160), (268, 137), (300, 120),
              (338, 118), (352, 130), (366, 205), (455, 215), (498, 252), (470, 300), (453, 332), (425, 378), (300, 374)]),
    ("thin", [(350, 128), (362, 108), (385, 97), (425, 97), (472, 104), (524, 104), (527, 128), (480, 133), (445, 132),
              (432, 152), (428, 178), (455, 215), (366, 205)]),
]}


def check(img, m, path):
    a = (m.astype(np.float32) / 255)[..., None]
    green = np.zeros_like(img)
    green[:] = (60, 200, 60)
    both = np.hstack([img, (img * a + green * (1 - a)).astype(np.uint8)])
    s = 1400 / both.shape[1]
    cv2.imwrite(str(path), cv2.resize(both, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])


def main():
    pics = sorted(glob.glob(sys.argv[1] + "/*"))
    match = json.loads((W / "match.json").read_text())
    report = {}

    # F: picture 1 as sent
    f = content(cv2.imread(pics[0]))
    cv2.imwrite(str(W / "base_F.png"), f)
    report["F"] = {"source": "his picture 1 as sent", "size": [f.shape[1], f.shape[0]]}

    # R: picture 2 from the 4K clip, colors fitted to his screenshot
    m2 = match[Path(pics[1]).name]
    assert m2["inliers"] > 500 and abs(m2["scale"] - 1) < 0.01, "picture 2 is not a full frame of the clip"
    big = frame_4k(m2["clip"], m2["frame"])
    r, before, after, M = color_fit(big, content(cv2.imread(pics[1])))
    cv2.imwrite(str(W / "base_R.png"), r)
    report["R"] = {"source": f"IMG_{m2['clip']}.mov frame {m2['frame']} at 4K", "size": [r.shape[1], r.shape[0]],
                   "color_rmse_to_his_screenshot_before": round(before, 2), "after": round(after, 2)}

    boxes = {"F": (0, 560, f.shape[1], 1330), "R": (100, 850, 2160, 2660)}
    for name, img in (("F", f), ("R", r)):
        mm = matte(img, boxes[name])
        outer = mm.copy()
        for kind, pts in HAND.get(name, []):
            poly = np.int32([[(x0 + X / z, y0 + Y / z) for X, Y in pts] for x0, y0, z in [ZOOM[name]]])
            cv2.fillPoly(outer, poly, 255, lineType=cv2.LINE_AA)
            if kind == "body":
                cv2.fillPoly(mm, poly, 255, lineType=cv2.LINE_AA)
        cv2.imwrite(str(W / f"matte_{name}.png"), mm)       # solid parts only: these pixels are put back exactly
        cv2.imwrite(str(W / f"outer_{name}.png"), outer)    # plus thin parts (handlebars): what the model is shown
        check(img, outer, W / f"check_{name}.jpg")
        ys, xs = np.where(mm > 128)
        report[name]["truck_box"] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    (W / "prep.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
