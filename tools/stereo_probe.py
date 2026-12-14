"""Level-matched stereo-width auditions of the first 15 seconds."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("L:/BrazilHeroes")
OUT = ROOT / "Benchmarks" / "V04-Stereo-AB"
GOLD = ROOT / "Benchmarks" / ".wav"
WHOLE = ROOT / "Benchmarks" / "V04-Quality" / "whole.wav"
V03 = ROOT / "Musicas" / "BRH-001-ACE-v03-Luna-seed123.wav"


def matrix(width):
    # Mid unchanged; Side multiplied by width. Negative coefficients are intentional.
    direct = (1 + width) / 2
    cross = (1 - width) / 2
    return f"pan=stereo|c0={direct}*c0{cross:+}*c1|c1={cross}*c0+{direct}*c1"


def measure(path, filters):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-t", "15",
         "-af", filters + ",ebur128=peak=true", "-f", "null", "NUL"],
        capture_output=True, text=True, check=True,
    )
    summary = result.stderr.rsplit("Summary:", 1)[-1]
    lufs = float(re.search(r"I:\s*([-\d.]+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s*([-\d.]+) dBFS", summary)[1])
    return lufs, peak


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cases = [
        ("00-referencia-limpa", GOLD, 1.0),
        ("01-whole-estereo-original", WHOLE, 1.0),
        ("02-whole-estereo-reduzido", WHOLE, 0.5),
        ("03-luna-estereo-original", V03, 1.0),
        ("04-luna-estereo-ampliado", V03, 2.0),
    ]
    rows = []
    for label, source, width in cases:
        filt = matrix(width)
        loudness, peak = measure(source, filt)
        rows.append(dict(label=label, source=str(source), side_multiplier=width,
                         filter=filt, input_lufs=loudness, input_dbtp=peak))
    # A single target for all versions, with at least 1 dB true-peak headroom.
    target = min(-18.0, *(r["input_lufs"] - r["input_dbtp"] - 1.1 for r in rows))
    for row in rows:
        gain = target - row["input_lufs"]
        dest = OUT / (row["label"] + ".wav")
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-v", "error", "-n", "-i", row["source"],
             "-t", "15", "-af", row["filter"] + f",volume={gain:.3f}dB",
             "-c:a", "pcm_s24le", str(dest)], check=True,
        )
        lufs, peak = measure(dest, "anull")
        row.update(gain_db=gain, output_lufs=lufs, output_dbtp=peak)
        print(dest.name, f"{lufs} LUFS, {peak} dBTP", flush=True)
    (OUT / "manifest.json").write_text(
        json.dumps(dict(target_lufs=target, files=rows), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
