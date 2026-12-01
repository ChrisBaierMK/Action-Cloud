#!/usr/bin/env python3
"""Cut the long version of the truck-with-flag video from a shot list, on the song's bars.

    python3 edit/ram-flag/cut60.py <plan.json> <out.mp4>          (run from reels/)

plan.json:
    {"bpm": 140, "clips": {"F": {"file": "work/video6/F.mp4", "box": [0.06, 0.40, 0.80, 0.75]}, ...},
     "shots": [["F", 2], ["S", 2], ["B", 1], ...]}        # clip key, length in bars (0.5, 1, 2 ...)
    A shot may name its first frame: ["R", 2, 30]. Otherwise each clip is used from frame SKIP on, one piece after
    the other, so no frame is shown twice. "box" is the truck in frame 0 (shares of the frame); with it the slow
    wander of the truck is taken out of each piece (cut3.steady); without it the piece is used as it is.
    Per clip also: "from" (first frame for sequential use), "loop" (first and last frame are the same picture),
    "float" (add a small drone float), "zoom" ([factor, anchor x, anchor y]: enlarge to crop something out).

Cuts fall on the bar grid: bar = 4 beats = 240 / bpm seconds. The song ("România mea", from 0:40) is added in the app.
"""
import hashlib, json, subprocess, sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cut3

SKIP = 6          # shots settle in their first frames
HERE = Path(__file__).resolve().parent


def probe_fast(path):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                                   "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout)["streams"][0]
    n, d = j["r_frame_rate"].split("/")
    return int(j["width"]), int(j["height"]), float(n) / float(d)


def track(c):
    """Where the truck is in every frame of a clip. Following it takes about 20 s a clip, so the result is kept."""
    key = hashlib.sha1(f"{c['path']}|{c['box']}|{c['path'].stat().st_size}".encode()).hexdigest()[:12]
    f = HERE / "work" / "tracks" / f"{key}.npz"
    if f.exists():
        d = np.load(f)
        return d["t"], (float(d["centre"][0]), float(d["centre"][1]))
    t, centre = cut3.follow(c["frames"], c["box"])
    f.parent.mkdir(exist_ok=True)
    np.savez(f, t=t, centre=np.array(centre))
    return t, centre


def drone_float(frames, fps, seed, t0):
    """Small, smooth camera movement: a slow sway plus quicker bobs, a few pixels, a fraction of a degree."""
    h, w = frames[0].shape[:2]
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * np.pi, 8)
    out = []
    for j, f in enumerate(frames):
        t = (t0 + j) / fps
        dx = 7 * np.sin(2 * np.pi * 0.55 * t + ph[0]) + 3 * np.sin(2 * np.pi * 1.7 * t + ph[1])
        dy = 8 * np.sin(2 * np.pi * 0.8 * t + ph[2]) + 4 * np.sin(2 * np.pi * 2.4 * t + ph[3]) + 2 * np.sin(2 * np.pi * 5.1 * t + ph[4])
        rot = 0.22 * np.sin(2 * np.pi * 0.45 * t + ph[5])
        sc = 1.035 + 0.005 * np.sin(2 * np.pi * 0.35 * t + ph[6])
        M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, sc)
        M[0, 2] += dx
        M[1, 2] += dy
        out.append(cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE))
    return out


def main():
    plan = json.loads(Path(sys.argv[1]).read_text())
    dst = sys.argv[2]
    clips = {}
    for k, c in plan["clips"].items():
        p = HERE / c["file"]
        w, h, fps = probe_fast(p)
        clips[k] = {"path": p, "frames": None, "next": c.get("from", SKIP), "box": c.get("box"), "size": (w, h), "fps": fps,
                    "loop": c.get("loop", False), "float": c.get("float", False), "seed": sum(map(ord, k)),
                    "zoom": c.get("zoom")}
    w, h = next(iter(clips.values()))["size"]
    fps = next(iter(clips.values()))["fps"]
    bar = 240.0 / plan["bpm"] * fps
    edges, t = [0], 0.0
    for s in plan["shots"]:
        t += s[1]
        edges.append(round(t * bar))
    enc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                            "-r", f"{fps}", "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                            "-shortest", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)], stdin=subprocess.PIPE)
    log = []
    for i, s in enumerate(plan["shots"]):
        key, need = s[0], edges[i + 1] - edges[i]
        c = clips[key]
        if c["frames"] is None:
            c["frames"] = cut3.read(c["path"])
            c["track"] = track(c) if c["box"] else None
        first = s[2] if len(s) > 2 else c["next"]
        n_all = len(c["frames"])
        if c["loop"]:   # first and last frame of this clip are the same picture: it runs on from its end to its start
            period = n_all - 1
            idx = [(first + j) % period for j in range(need)]
        else:
            if first + need > n_all:
                sys.exit(f"shot {i + 1}: clip {key} has {n_all} frames, needs {need} from frame {first}")
            idx = list(range(first, first + need))
        if len(s) <= 2:
            c["next"] = first + need
        part = [c["frames"][j] for j in idx]
        entry = {"shot": i + 1, "clip": key, "bars": s[1], "from_frame": first, "frames": need, "out_start_s": round(edges[i] / fps, 3)}
        if c["track"] is not None:
            t_all, centre = c["track"]
            first = idx[0]
            tp = t_all[idx].copy()
            tp[:, 0] -= tp[0, 0]
            tp[:, 1] -= tp[0, 1]
            tp[:, 2] /= tp[0, 2]
            entry["wander"] = cut3.report(tp, w, h, c["box"])
            part, z = cut3.steady(part, tp, (centre[0] + t_all[first, 0], centre[1] + t_all[first, 1]), fps)
            entry.update(z)
        if c["zoom"]:    # enlarge about a fixed point to crop something out: [factor, anchor x, anchor y] (anchors as shares)
            zs, ax, ay = c["zoom"]
            Mz = np.float32([[zs, 0, ax * w * (1 - zs)], [0, zs, ay * h * (1 - zs)]])
            part = [cv2.warpAffine(f, Mz, (w, h), flags=cv2.INTER_LANCZOS4) for f in part]
            entry["cropped_by_zoom"] = zs
        if c["float"]:   # a shot that came out locked like a tripod: give it the small float of a real drone
            part = drone_float(part, fps, c["seed"], edges[i])
            entry["float_added"] = True
        for f in part:
            enc.stdin.write(f.tobytes())
        log.append(entry)
    enc.stdin.close()
    enc.wait()
    total = edges[-1]
    Path(dst).with_suffix(".cut.json").write_text(json.dumps({"fps": fps, "bpm": plan["bpm"], "frames": total, "seconds": round(total / fps, 3),
                                                               "cuts_s": [round(e / fps, 3) for e in edges[1:-1]], "shots": log}, indent=1))
    used = {k: c["next"] for k, c in clips.items() if c["frames"] is not None}
    print(f"{dst}: {len(plan['shots'])} shots, {total} frames, {total / fps:.2f} s, {sum(s[1] for s in plan['shots']):g} bars")
    print("frames used per clip:", used)
    worst = max((e for e in log if "zoom_needed" in e), key=lambda e: e["zoom_needed"], default=None)
    if worst:
        print(f"largest correction: shot {worst['shot']} ({worst['clip']}), zoom needed {worst['zoom_needed']}, applied {worst['zoom']}")


if __name__ == "__main__":
    main()
