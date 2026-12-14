"""Generate BRH-001 V04 with the positively reviewed studio123 recipe."""
import json
import subprocess
import time
import urllib.request
from pathlib import Path
from loudness_probe import measure

ROOT = Path("L:/BrazilHeroes")
REPO = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:23765"
NAME = "BRH-001-ACE-v04-Studio123"
RAW = ROOT / "Musicas" / (NAME + ".wav")
MASTER = ROOT / "Musicas" / (NAME + "-loud-plus3.wav")
RECEIPT = ROOT / "Musicas" / (NAME + ".json")
FILTER = ("volume=3dB,aresample=192000,"
          "alimiter=limit=0.87096359:attack=5:release=50:level=0:latency=1,"
          "aresample=48000")


def call(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    for p in (RAW, MASTER, RECEIPT):
        if p.exists():
            raise FileExistsError(p)
    info = call("/api/info")
    if info["readiness"] != "ready" or info["busy"]:
        raise RuntimeError("ACE must be idle and ready")
    source = json.loads((ROOT / "Benchmarks/V04-Quality/studio123.json").read_text(encoding="utf-8"))
    opts = source["options"].copy()
    lyrics = (REPO / "letras/BRH-001-v01.txt").read_text(encoding="utf-8")
    tags = {
        "[Intro]": "[Intro - Bright Interlocking Guitars, Tight Drums]",
        "[Verse 1]": "[Verse 1 - Clear Male Lead, Sparse Rhythm Guitar]",
        "[Pre-Chorus]": "[Pre-Chorus - Male Lead, Rising Guitar Accents]",
        "[Chorus]": "[Chorus - Male Lead, Female Harmony, Wide Guitars]",
        "[Verse 2]": "[Verse 2 - Clear Male Lead, Sparse Rhythm Guitar]",
        "[Guitar Solo]": "[Guitar Solo - Melodic Lead Guitar, Tight Drums]",
        "[Bridge]": "[Bridge - Male Lead, Gentle Female Harmony]",
        "[Outro]": "[Outro - Bright Interlocking Guitars, Defined Drums]",
    }
    for old, new in tags.items():
        lyrics = lyrics.replace(old, new)
    opts.update(duration=180, lyrics=lyrics)
    start = time.monotonic()
    job = call("/api/sessions", opts)
    sid = job["id"]
    record = dict(id=sid, source_session=source["id"], options=job["options"], status=job["status"])
    RECEIPT.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print("session", sid, flush=True)
    while True:
        state = call("/api/sessions/" + sid)
        if state["status"] in ("complete", "failed", "stopped", "paused"):
            break
        time.sleep(2)
    record.update(state=state, status=state["status"], elapsed_seconds=round(time.monotonic()-start, 2))
    RECEIPT.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    if state["status"] != "complete":
        raise RuntimeError(state["status"])
    with urllib.request.urlopen(BASE + "/api/sessions/" + sid + "/wav", timeout=120) as r:
        data = r.read()
    if data[:4] != b"RIFF":
        raise ValueError("invalid WAV")
    RAW.write_bytes(data)
    subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(RAW), "-af", FILTER,
                    "-c:a", "pcm_s24le", str(MASTER)], check=True)
    for p in (RAW, MASTER):
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "null", "NUL"], check=True)
    record.update(original=measure(RAW), treated=measure(MASTER), filter=FILTER,
                  raw=str(RAW), master=str(MASTER))
    RECEIPT.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("id", "elapsed_seconds", "original", "treated", "master")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
