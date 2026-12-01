#!/usr/bin/env python3
"""Place the cut-out truck on a 9:16 canvas for the image model, and put the exact truck back afterwards.

    python3 edit/ram-flag/compose.py canvas                           -> work/canvas_F.png, canvas_R.png, flag_ro.png
    python3 edit/ram-flag/compose.py finish R <result> [keep.json]    -> work/final_R_<name>.png  (and check pictures)

Why two steps: an image model redraws everything it is given, and small lettering is where it slips. So the model
paints the scene around the truck, and afterwards the truck's own pixels from Chris's picture are laid back over the
model's truck. Three things stay the model's, because a photo of a parked truck cannot supply them:
  - the wheels (they must spin and carry snow), traced by hand in MODEL_PARTS;
  - snow in front of the truck (flakes, spray): found as pixels far brighter than the truck and colorless;
  - anything the model put in front of the truck on purpose (the flagpole): polygons in keep.json, in final-picture
    pixels, written after looking at the result.
The model also tends to brighten the truck. Instead of touching the truck, the model's whole picture is brought to the
truck's own tone (one gain and offset per channel, measured on the body), so the scene fits the truck, not the reverse.
"""
import json, sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "edit" / "ram-flag" / "work"
CW, CH = 1440, 2560
GRAY = (128, 128, 128)
# truck width as a share of the frame, left edge, and the line the tires stand on (share of frame height)
LAYOUT = {"F": {"width": 0.56, "left": 0.04, "ground": 0.70},
          "R": {"width": 0.62, "left": 0.06, "ground": 0.72}}
# Wheels and the tow hitch, traced on a zoom of the base picture: (zoom origin x, y, zoom factor), then polygons.
MODEL_PARTS = {"R": ((240, 1900, 0.75), [
    [(45, 200), (55, 165), (80, 150), (120, 153), (150, 180), (165, 230), (168, 290), (160, 330), (135, 350), (95, 352),
     (60, 335), (42, 290), (38, 240)],                                                    # front left wheel
    [(420, 215), (432, 190), (470, 180), (515, 183), (540, 205), (560, 240), (578, 290), (600, 330), (608, 380),
     (600, 420), (580, 450), (540, 458), (490, 455), (450, 430), (425, 380), (415, 320), (415, 260)],  # rear left wheel
    [(868, 292), (872, 350), (900, 392), (960, 405), (1030, 395), (1062, 350), (1066, 292)],  # far rear tire, tow hitch
])}


def place(name):
    L = LAYOUT[name]
    base = cv2.imread(str(W / f"base_{name}.png"))
    inner = cv2.imread(str(W / f"matte_{name}.png"), 0)
    outer = cv2.imread(str(W / f"outer_{name}.png"), 0)
    parts = np.zeros(inner.shape, np.uint8)
    if name in MODEL_PARTS:
        (zx, zy, z), polys = MODEL_PARTS[name]
        for p in polys:
            cv2.fillPoly(parts, [np.int32([(zx + X / z, zy + Y / z) for X, Y in p])], 255, lineType=cv2.LINE_AA)
    ys, xs = np.where(outer > 128)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    s = L["width"] * CW / (x1 - x0)
    pad = 12
    x0, y0, x1, y1 = max(x0 - pad, 0), max(y0 - pad, 0), min(x1 + pad, base.shape[1]), min(y1 + pad, base.shape[0])
    size = (round((x1 - x0) * s), round((y1 - y0) * s))
    ox = round(L["left"] * CW - pad * s)
    oy = round(L["ground"] * CH - size[1] + pad * s)
    full = {}
    for k, src in (("truck", base), ("inner", inner), ("outer", outer), ("model", parts)):
        full[k] = np.zeros((CH, CW) + ((3,) if k == "truck" else ()), np.uint8)
        full[k][oy:oy + size[1], ox:ox + size[0]] = cv2.resize(src[y0:y1, x0:x1], size, interpolation=cv2.INTER_AREA)
    return full, {"scale": round(float(s), 4), "offset": [int(ox), int(oy)], "size": list(size)}


def canvas():
    info = {}
    for name in LAYOUT:
        full, info[name] = place(name)
        a = (full["outer"].astype(np.float32) / 255)[..., None]
        can = (full["truck"] * a + np.array(GRAY, np.float32) * (1 - a)).astype(np.uint8)
        cv2.imwrite(str(W / f"canvas_{name}.png"), can)
        for k in full:
            cv2.imwrite(str(W / f"place_{k}_{name}.png"), full[k])
    # the flag's design as a plain reference: three equal vertical bands, blue at the pole
    flag = np.zeros((600, 900, 3), np.uint8)
    flag[:, :300], flag[:, 300:600], flag[:, 600:] = (0x7F, 0x2B, 0x00), (0x16, 0xD1, 0xFC), (0x26, 0x11, 0xCE)  # BGR
    cv2.imwrite(str(W / "flag_ro.png"), flag)
    (W / "canvas.json").write_text(json.dumps(info, indent=1))
    print(json.dumps(info))


def finish(name, result, keep=None, tone=1.0):
    out = cv2.imread(result)
    if not 0.98 < (out.shape[1] / out.shape[0]) / (CW / CH) < 1.02:
        sys.exit(f"result is not 9:16: {out.shape[1]}x{out.shape[0]}")
    out = cv2.resize(out, (CW, CH), interpolation=cv2.INTER_AREA if out.shape[1] > CW else cv2.INTER_LANCZOS4)
    truck = cv2.imread(str(W / f"place_truck_{name}.png"))
    inner = cv2.imread(str(W / f"place_inner_{name}.png"), 0)
    parts = cv2.imread(str(W / f"place_model_{name}.png"), 0)

    # where did the model put the truck? (it should be the same place; a small shift is followed, never a distortion)
    orb = cv2.ORB_create(6000)
    ka, da = orb.detectAndCompute(cv2.cvtColor(truck, cv2.COLOR_BGR2GRAY), (inner > 200).astype(np.uint8) * 255)
    kb, db = orb.detectAndCompute(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), None)
    good = [m for m, n in (p for p in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(da, db, k=2) if len(p) == 2) if m.distance < 0.75 * n.distance]
    A = np.float32([ka[m.queryIdx].pt for m in good])
    B = np.float32([kb[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(A, B, method=cv2.RANSAC, ransacReprojThreshold=2.0)
    n_in = int(inl.sum()) if inl is not None else 0
    scale = float(np.hypot(M[0, 0], M[1, 0])) if M is not None else 0
    rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))) if M is not None else 0
    rep = {"matches": n_in, "scale": round(scale, 4), "rot_deg": round(rot, 3), "dx": round(float(M[0, 2]), 2), "dy": round(float(M[1, 2]), 2)}
    rep["ok"] = bool(n_in >= 60 and abs(scale - 1) <= 0.06 and abs(rot) <= 1.5)
    if not rep["ok"]:
        print("the model moved or redrew the truck too far to lay ours back:", rep)
    t = cv2.warpAffine(truck, M, (CW, CH), flags=cv2.INTER_LANCZOS4)
    m = cv2.erode(cv2.warpAffine(inner, M, (CW, CH), flags=cv2.INTER_LINEAR), np.ones((5, 5), np.uint8))
    mp = cv2.warpAffine(parts, M, (CW, CH), flags=cv2.INTER_LINEAR)

    # 1. tone: bring the model's picture to the truck's own tone, measured on the body (robust line fit per channel)
    body = cv2.erode(((m > 250) & (mp < 5)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    ob, tb = cv2.GaussianBlur(out, (0, 0), 3), cv2.GaussianBlur(t, (0, 0), 3)
    outf = out.astype(np.float32)
    rep["tone"] = []
    for c in range(3):
        x, y = ob[..., c][body].astype(np.float64), tb[..., c][body].astype(np.float64)
        w = np.ones_like(x)
        for _ in range(8):
            a, b = np.linalg.lstsq(np.stack([x, np.ones_like(x)], 1) * w[:, None], y * w, rcond=None)[0]
            w = 1 / np.maximum(1, np.abs(a * x + b - y) / 8.0)
        a, b = 1 + (a - 1) * tone, b * tone
        outf[..., c] = outf[..., c] * a + b
        rep["tone"].append([round(float(a), 3), round(float(b), 1)])
    out2 = np.clip(outf, 0, 255).astype(np.uint8)

    # 2. snow in front of the truck stays the model's: far brighter than the truck there, and nearly colorless
    Lo = cv2.cvtColor(out2, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Lt = cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32)
    mx, mn = out2.max(axis=2).astype(np.float32), out2.min(axis=2).astype(np.float32)
    sat = (mx - mn) / np.maximum(mx, 1)
    snow = np.clip((Lo - Lt - 30) / 40, 0, 1) * np.clip((0.40 - sat) / 0.15, 0, 1)
    decal = cv2.dilate((Lt > 140).astype(np.uint8), np.ones((13, 13), np.uint8)).astype(np.float32)  # beside white lettering, brighter = a redrawn letter
    snow = cv2.GaussianBlur(snow * (1 - decal), (0, 0), 0.8)

    # 3. where the photo's pixels go
    ys = np.where(m > 128)[0]
    top, bottom = ys.min(), ys.max()
    fade = np.clip((bottom - np.arange(CH)) / (0.03 * (bottom - top)), 0, 1)
    alpha = (cv2.GaussianBlur(m, (0, 0), 1.6).astype(np.float32) / 255) * fade[:, None]
    alpha *= 1 - cv2.GaussianBlur(cv2.dilate(mp, np.ones((7, 7), np.uint8)), (0, 0), 2.5).astype(np.float32) / 255
    km = np.zeros((CH, CW), np.uint8)
    if keep:
        for p in json.loads(Path(keep).read_text()):
            cv2.fillPoly(km, [np.int32(p)], 255, lineType=cv2.LINE_AA)
        alpha *= 1 - cv2.GaussianBlur(km, (0, 0), 1.5).astype(np.float32) / 255
    # the same four layers, in the still's own place, for lock.py to follow through the video
    np.savez_compressed(W / f"lock_{name}_{Path(result).stem}.npz", truck=t, mask=m, parts=mp, keep=km)
    solid = alpha.copy()
    alpha *= 1 - snow
    final = (t * alpha[..., None] + out2 * (1 - alpha[..., None])).astype(np.uint8)

    stem = Path(result).stem
    cv2.imwrite(str(W / f"final_{name}_{stem}.png"), final)
    inside = m > 128
    rep["truck_pixels_from_photo"] = round(float((alpha[inside] > 0.95).mean()), 3)
    rep["snow_kept_in_front"] = round(float((snow[solid > 0.5] > 0.5).mean()), 4)
    rep["model_truck_was_off_by_levels"] = round(float(np.abs(out.astype(int) - t.astype(int)).mean(axis=2)[body].mean()), 1)
    sheet = np.hstack([cv2.resize(x, (720, 1280), interpolation=cv2.INTER_AREA) for x in (out, final)])
    cv2.imwrite(str(W / f"check_final_{name}_{stem}.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    x0, y0, x1, y1 = max(xs0 := int(np.where(inside)[1].min()) - 60, 0), max(top - 60, 0), min(int(np.where(inside)[1].max()) + 140, CW), min(bottom + 120, CH)
    cv2.imwrite(str(W / f"zoom_final_{name}_{stem}.jpg"), np.vstack([out[y0:y1, x0:x1], final[y0:y1, x0:x1]]), [cv2.IMWRITE_JPEG_QUALITY, 92])
    rep["zoom_origin"] = [int(x0), int(y0)]
    print(json.dumps(rep))


if __name__ == "__main__":
    if sys.argv[1] == "canvas":
        canvas()
    else:
        finish(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
