#!/usr/bin/env python3
"""Put a song under a finished cut, with the cut's bars on the song's bars.

    python3 edit/ram-flag/song.py <cut.mp4> <song file> <out.mp4> [--from 40] [--bpm 140] [--report]

The cut is made on a bar grid (cut60.py, 4 beats to the bar). This finds the song's exact tempo near the plan's tempo,
the beat nearest to the wanted start, and which of four beats carries the bar ("the one"), then starts the song on
that downbeat. It prints how far the last cut would sit off the beat if the song's tempo differs from the plan's, so
the cut can be re-made at the measured tempo when that is more than a few hundredths of a second.

Sound: the song alone (no other sound in these cuts), loudness brought to -14 LUFS with a true peak of -1.5 dBFS in
two passes, a 1.2 s fade at the end, AAC 256k at 48 kHz. The picture is copied, not encoded again.
--report prints the measurements and writes nothing.
"""
import argparse, json, subprocess, sys
from pathlib import Path

import numpy as np

SR, HOP, N = 22050, 256, 1024


def decode(path, start=None, dur=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start}"]
    if dur is not None:
        cmd += ["-t", f"{dur}"]
    cmd += ["-i", str(path), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def envelopes(x):
    """Onset strength over time: all frequencies, and below 150 Hz (the kick drum)."""
    fr = np.lib.stride_tricks.sliding_window_view(x, N)[::HOP] * np.hanning(N)
    S = np.log1p(40 * np.abs(np.fft.rfft(fr, axis=1)))
    f = np.fft.rfftfreq(N, 1 / SR)

    def flux(M):
        d = np.maximum(M[1:] - M[:-1], 0).sum(axis=1)
        d = d - np.convolve(d, np.ones(43) / 43, mode="same")
        return np.maximum(d, 0)

    return flux(S), flux(S[:, f < 150])


def comb(env, period, phase, fps):
    """Mean onset strength on a grid of beats (period and phase in seconds)."""
    t = np.arange(phase, len(env) / fps - 0.05, period)
    i = t * fps
    lo = np.floor(i).astype(int)
    w = i - lo
    lo = np.clip(lo, 0, len(env) - 2)
    return float((env[lo] * (1 - w) + env[lo + 1] * w).mean())


def analyse(song, start, length, bpm):
    t0 = max(0.0, start - 4.0)
    x = decode(song, t0, length + 8.0)
    if len(x) < SR * 10:
        sys.exit("the song file is shorter than the wanted start plus ten seconds")
    env, low = envelopes(x)
    fps = SR / HOP
    best = (-1, bpm, 0.0)
    for b in np.arange(bpm - 1.5, bpm + 1.5001, 0.01):          # tempo to a hundredth of a beat per minute
        period = 60.0 / b
        for ph in np.arange(0, period, 0.004):
            s = comb(env, period, ph, fps)
            if s > best[0]:
                best = (s, float(b), float(ph))
    score, b, ph = best
    flat = float(env.mean())
    period = 60.0 / b
    # which of the four beat classes is the bar's first beat: the one with the strongest low end
    cls = [comb(low, 4 * period, ph + k * period, fps) for k in range(4)]
    k = int(np.argmax(cls))
    beats = np.arange(ph + k * period, len(env) / fps, 4 * period) + t0     # downbeats in song time
    beat_any = np.arange(ph, len(env) / fps, period) + t0
    down = float(beats[np.argmin(np.abs(beats - start))])
    near = float(beat_any[np.argmin(np.abs(beat_any - start))])
    return {"bpm": round(b, 2), "beat_strength_vs_average": round(score / max(flat, 1e-9), 2),
            "nearest_beat_s": round(near, 3), "start_on_downbeat_s": round(down, 3),
            "downbeat_confidence": round(float(max(cls) / (np.mean(cls) + 1e-9)), 2), "analysed_from_s": round(t0, 2)}


def loudness(path, af):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", af + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    txt = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1]
    return json.loads(txt)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cut")
    ap.add_argument("song")
    ap.add_argument("out")
    ap.add_argument("--from", dest="start", type=float, default=40.0)
    ap.add_argument("--bpm", type=float, default=140.0)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", a.cut],
                               capture_output=True, text=True, check=True).stdout.strip())
    m = analyse(a.song, a.start, dur, a.bpm)
    bars = dur / (240.0 / a.bpm)
    m["last_cut_off_the_beat_s"] = round(abs(dur * (1 - a.bpm / m["bpm"])), 3)
    m["cut_seconds"], m["cut_bars_at_plan_tempo"] = round(dur, 3), round(bars, 2)
    print(json.dumps(m))
    if a.report:
        return
    s = m["start_on_downbeat_s"]
    trim = f"atrim=start={s:.4f}:end={s + dur:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={dur - 1.2:.3f}:d=1.2"
    L = loudness(a.song, trim)
    norm = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}"
            f":measured_thresh={L['input_thresh']}:offset={L['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.cut, "-i", a.song,
                    "-filter_complex", f"[1:a]{trim},{norm},aresample=48000,apad=whole_dur={dur:.4f}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", f"{dur:.4f}",
                    "-movflags", "+faststart", a.out], check=True)
    chk = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.out, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = chk[chk.rindex("Summary:"):]
    integ = [l.split()[1] for l in tail.splitlines() if l.strip().startswith("I:")][0]
    peak = [l.split()[1] for l in tail.splitlines() if l.strip().startswith("Peak:")][0]
    print(f"{a.out}: song from {s:.3f} s, loudness {integ} LUFS, true peak {peak} dBFS, {Path(a.out).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
