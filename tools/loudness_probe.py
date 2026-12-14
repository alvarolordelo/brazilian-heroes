"""Loudness auditions of BRH vocal-prompt renders, without overwriting masters."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("L:/BrazilHeroes")
OUT = ROOT / "Benchmarks" / "V05-Loudness"
SOURCES = {
    "V02": ROOT / "Musicas" / "BRH-001-ACE-v02-seed123.wav",
    "V03-Luna": ROOT / "Musicas" / "BRH-001-ACE-v03-Luna-seed123.wav",
    "studio42": ROOT / "Benchmarks" / "V04-Quality" / "studio42.wav",
    "studio123": ROOT / "Benchmarks" / "V04-Quality" / "studio123.wav",
    "steps32": ROOT / "Benchmarks" / "V04-Quality" / "steps32.wav",
}


def measure(path, start=None, duration=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats"]
    if start is not None:
        cmd += ["-ss", str(start)]
    cmd += ["-i", str(path)]
    if duration is not None:
        cmd += ["-t", str(duration)]
    cmd += ["-af", "ebur128=peak=true", "-f", "null", "NUL"]
    log = subprocess.run(cmd, capture_output=True, text=True, check=True).stderr
    summary = log.rsplit("Summary:", 1)[-1]
    return {
        "lufs": float(re.search(r"I:\s*([-\d.]+) LUFS", summary)[1]),
        "dbtp": float(re.search(r"Peak:\s*([-\d.]+) dBFS", summary)[1]),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, source in SOURCES.items():
        original = measure(source)
        dest = OUT / f"{name}-loud-plus3.wav"
        # Oversampled peak protection; no EQ, stereo manipulation or automatic makeup.
        filters = ("volume=3dB,aresample=192000,"
                   "alimiter=limit=0.87096359:attack=5:release=50:level=0:latency=1,"
                   "aresample=48000")
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-v", "error", "-n", "-i", str(source),
             "-af", filters, "-c:a", "pcm_s24le", str(dest)], check=True,
        )
        measured = measure(dest)
        if measured["dbtp"] > -1.0:
            raise ValueError(f"Insufficient peak headroom: {dest}")
        row = dict(name=name, source=str(source), output=str(dest),
                   filters=filters, original=original, boosted=measured,
                   original_intro=measure(source, 0, 15),
                   original_next=measure(source, 15, 15))
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    # Pure gain comparison, identical music and stereo, with no dynamics processing.
    # studio42 has enough peak headroom for a modest +1 dB linear increase.
    source = SOURCES["studio42"]
    dest = OUT / "studio42-linear-plus1.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", "-n", "-i", str(source),
                    "-af", "volume=1dB", "-c:a", "pcm_s24le", str(dest)], check=True)
    linear = measure(dest)
    print("studio42 linear +1 dB:", linear, flush=True)
    (OUT / "manifest.json").write_text(
        json.dumps(dict(tests=rows, linear_plus1=linear), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
