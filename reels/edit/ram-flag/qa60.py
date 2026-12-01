#!/usr/bin/env python3
"""Check a finished cut and make the copy that is sent.

    python3 edit/ram-flag/qa60.py <cut.mp4> <share.mp4>          (run from reels/)

Reads <cut>.cut.json (written by cut60.py). Checks: picture size, frame count against the plan, that the detected
cuts sit on the planned bar grid, and writes two contact sheets: the middle frame of every shot (<cut>.sheet.jpg)
and the first and last frame of every shot (<cut>.firstlast.jpg). Read both before sending.
Then writes the share copy: H.264 CRF 23, AAC, fast start (CRF 19 came to 113 MB for 62 s: too heavy to send).
"""
import json, subprocess, sys
from pathlib import Path

import cv2
import numpy as np


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    plan = json.loads(src.with_suffix(".cut.json").read_text())
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                                   "stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration", "-of", "json", str(src)],
                                  capture_output=True, text=True, check=True).stdout)["streams"]
    v = next(s for s in j if s["codec_type"] == "video")
    a = next((s for s in j if s["codec_type"] == "audio"), None)
    frames = int(v["nb_read_frames"])
    print(f"picture {v['width']}x{v['height']} at {v['r_frame_rate']}, {frames} frames (plan {plan['frames']}), "
          f"{frames / plan['fps']:.2f} s; sound track: {'yes, ' + a['duration'] + ' s' if a else 'none'}")
    ok = v["width"] == "1080" or int(v["width"]) == 1080
    ok &= int(v["height"]) == 1920 and frames == plan["frames"]

    # cuts: a cut is a frame whose picture differs sharply from the one before; compare with the plan
    cap = cv2.VideoCapture(str(src))
    prev, diffs, mids = None, [], {}
    want = {round(s["out_start_s"] * plan["fps"]) + s["frames"] // 2: s for s in plan["shots"]}
    ends = {}
    for s in plan["shots"]:
        a = round(s["out_start_s"] * plan["fps"])
        ends[a + 2] = (s, True)
        ends[a + s["frames"] - 3] = (s, False)
    fl = {}
    n = 0
    while True:
        okf, f = cap.read()
        if not okf:
            break
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (90, 160), interpolation=cv2.INTER_AREA).astype(np.float32)
        diffs.append(0.0 if prev is None else float(np.abs(g - prev).mean()))
        prev = g
        if n in want:
            mids[n] = cv2.resize(f, (216, 384), interpolation=cv2.INTER_AREA)
        if n in ends:
            fl[n] = cv2.resize(f, (126, 224), interpolation=cv2.INTER_AREA)
        n += 1
    d = np.array(diffs)
    planned = [round(c * plan["fps"]) for c in plan["cuts_s"]]
    at_cuts = d[planned]
    elsewhere = np.delete(d, planned)
    print(f"picture change at the {len(planned)} planned cuts: smallest {at_cuts.min():.1f}, median {np.median(at_cuts):.1f}; "
          f"largest change anywhere else: {elsewhere.max():.1f} (frame {int(np.argmax(np.where(np.isin(np.arange(len(d)), planned), 0, d)))})")
    weak = [round(planned[i] / plan["fps"], 2) for i in np.where(at_cuts < elsewhere.max())[0]]
    print("planned cuts that change the picture less than the busiest uncut frame:", weak or "none")

    tiles = []
    for k in sorted(mids):
        s = want[k]
        t = mids[k].copy()
        cv2.rectangle(t, (0, 0), (216, 24), (0, 0, 0), -1)
        cv2.putText(t, f"{s['shot']} {s['clip']} {s['bars']:g}b {s['out_start_s']:.1f}s", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
        tiles.append(t)
    cols = 9
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
    cv2.imwrite(str(src.with_suffix(".sheet.jpg")), sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])

    # first and last frame of every shot: this sheet caught faults the middle frames did not show
    tiles = []
    for k in sorted(fl):
        s, first = ends[k]
        t = fl[k].copy()
        if first:
            cv2.rectangle(t, (0, 0), (126, 15), (0, 0, 0), -1)
            cv2.putText(t, f"{s['shot']} {s['clip']}", (3, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
        tiles.append(t)
    cols = 14
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(str(src.with_suffix(".firstlast.jpg")), np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]),
                [cv2.IMWRITE_JPEG_QUALITY, 85])

    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src), "-c:v", "libx264", "-crf", "23", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], check=True)
    print(f"share copy: {dst} ({dst.stat().st_size / 1e6:.1f} MB); checks {'passed' if ok else 'FAILED'}")


if __name__ == "__main__":
    main()
