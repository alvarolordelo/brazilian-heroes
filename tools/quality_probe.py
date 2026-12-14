"""Controlled ACE Flash auditions, using the already-running local service."""
import argparse
import json
import subprocess
import time
import urllib.request
from pathlib import Path

BASE = "http://127.0.0.1:23765"
ROOT = Path("L:/BrazilHeroes")
OUT = ROOT / "Benchmarks" / "V04-Quality"
CAPTION = (
    "Melodic alternative rock, polished studio recording, bright articulate interlocking "
    "electric guitars with light overdrive, tight defined bass guitar, punchy acoustic drums, "
    "clear centered Brazilian Portuguese male lead vocal, distinct female alto harmony "
    "in the chorus, spacious stereo mix, natural transients, clear separation between instruments."
)
LYRICS = """[Intro - Bright Interlocking Guitars, Tight Drums]

[Verse 1 - Clear Male Lead, Sparse Rhythm Guitar]
O tempo corre e eu não vou parar
Há tantos sonhos pra realizar
Mesmo que tentem me impedir
Existe um fogo dentro de mim

[Chorus - Male Lead, Female Harmony, Wide Guitars]
A força pra mudar!
Ninguém pode arrancar!
O amanhã está em nossas mãos
A liberdade em nossos corações
"""

def call(path, payload=None):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def run(label, changes):
    dest = OUT / (label + ".wav")
    receipt = OUT / (label + ".json")
    if dest.exists() or receipt.exists():
        raise FileExistsError(label)
    opts = dict(caption=CAPTION, lyrics=LYRICS, seed=42, duration=45,
                bpm=167, keyscale="B♭ major", timesignature=4, abc=False,
                streaming=True, sampler="midpoint", steps=16, cfg_scale=1.0,
                concurrency=1)
    opts.update(changes)
    start = time.monotonic()
    job = call("/api/sessions", opts)
    sid = job["id"]
    result = dict(label=label, id=sid, options=job.get("options", opts))
    receipt.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(label, sid, flush=True)
    while True:
        state = call("/api/sessions/" + sid)
        if state["status"] in ("complete", "failed", "stopped", "paused"):
            break
        time.sleep(2)
    result.update(status=state["status"], elapsed_seconds=round(time.monotonic()-start, 2))
    result["state"] = state
    receipt.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    if state["status"] != "complete":
        print(label, state["status"], flush=True)
        return
    with urllib.request.urlopen(BASE + "/api/sessions/" + sid + "/wav", timeout=120) as src:
        data = src.read()
    if data[:4] != b"RIFF":
        raise ValueError("WAV response invalid")
    dest.write_bytes(data)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(dest), "-f", "null", "NUL"], check=True)
    print(label, "complete", result["elapsed_seconds"], str(dest), flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("tests", nargs="+", choices=["studio42", "studio123", "steps32", "whole", "instrumental", "gold45"])
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    variants = {"studio42": {}, "studio123": {"seed": 123},
                "steps32": {"steps": 32}, "whole": {"streaming": False},
                "instrumental": {"lyrics": "", "caption": CAPTION.replace(
                    "clear centered Brazilian Portuguese male lead vocal, distinct female alto harmony "
                    "in the chorus, ", "instrumental, ")},
                "gold45": {"caption": "Energetic melodic alternative rock, distorted electric guitars, driving bass, live drums, instrumental, 160 BPM",
                           "lyrics": "", "bpm": None, "keyscale": None, "timesignature": None}}
    for name in args.tests:
        info = call("/api/info")
        if info["readiness"] != "ready" or info["busy"]:
            raise RuntimeError("ACE service not idle and ready")
        run(name, variants[name])
