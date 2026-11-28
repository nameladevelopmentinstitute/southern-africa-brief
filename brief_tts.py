#!/usr/bin/env python3
"""
brief_tts.py: turn a Southern Africa Brief script into one MP3 with Google Cloud Text-to-Speech.

Everyday use (on your Mac):
    1. Copy the spoken script from the day's doc.
    2. In Terminal:  python3 ~/SouthernAfricaBrief/brief_tts.py
    3. The MP3 appears on your Desktop, named with today's date.

Other options:
    python3 brief_tts.py episode.txt            read the script from a text file instead of the clipboard
    python3 brief_tts.py --voices               list the British English voices you can use
    python3 brief_tts.py --samples              make a 10-second sample of each WaveNet voice on your Desktop
    python3 brief_tts.py --voice en-GB-Wavenet-B choose a different voice for this run
    python3 brief_tts.py --date 2026-11-26      name the file for a different date

Your Google API key is read from the macOS Keychain (item "google-tts-key"),
or from the environment variable GOOGLE_TTS_API_KEY. It is never printed.
Uses only Python's standard library: nothing to install.
"""

import argparse
import base64
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://texttospeech.googleapis.com/v1"
DEFAULT_VOICE = "en-GB-Wavenet-A"   # change after listening to the samples
LANGUAGE = "en-GB"
MAX_BYTES = 4500                    # Google accepts up to 5,000 bytes of text per request
FREE_MONTHLY_WAVENET = 1_000_000    # characters per month free on WaveNet voices
DESKTOP = os.path.expanduser("~/Desktop")


def api_key():
    key = os.environ.get("GOOGLE_TTS_API_KEY", "").strip()
    if key:
        return key
    try:
        key = subprocess.run(
            ["security", "find-generic-password", "-s", "google-tts-key", "-w"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        key = ""
    if not key:
        sys.exit(
            "No Google API key found.\n"
            "Store it once with:\n"
            '  security add-generic-password -s google-tts-key -a "$USER" -w\n'
            "(Terminal asks you to paste the key; nothing is shown on screen.)"
        )
    return key


def call(path, key, body=None):
    url = f"{API}/{path}{'&' if '?' in path else '?'}key={urllib.parse.quote(key)}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET",
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        try:
            detail = json.loads(detail)["error"]["message"]
        except Exception:
            pass
        sys.exit(f"Google returned an error ({e.code}): {detail}")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach Google: {e.reason}. Check your internet connection.")


def clean(text):
    """Keep only what should be spoken: drop section labels, markdown and stray symbols."""
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            lines.append("")
            continue
        s = re.sub(r"\*\*\[[^\]]*\]\*\*", "", s)          # **[STORY 1: ...]**
        if re.fullmatch(r"\[[^\]]*\]", s):                 # a bare [LABEL] line
            continue
        if re.match(r"^(#+\s|Paste \d+ of \d+)", s):       # headings, chunk headers
            continue
        s = s.replace("**", "").replace("__", "").replace("`", "")
        s = re.sub(r"^\s*[-*]\s+", "", s)                  # bullet markers
        lines.append(s.strip())
    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    return out


def chunks(text, limit=MAX_BYTES):
    """Split at sentence ends so no request exceeds Google's size limit."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    parts, cur = [], ""
    for s in sentences:
        cand = f"{cur} {s}".strip() if cur else s
        if len(cand.encode("utf-8")) <= limit:
            cur = cand
            continue
        if cur:
            parts.append(cur)
        while len(s.encode("utf-8")) > limit:              # a single very long sentence
            cut = s[: limit // 2].rsplit(" ", 1)[0]
            parts.append(cut)
            s = s[len(cut):].strip()
        cur = s
    if cur:
        parts.append(cur)
    return parts


def synthesise(text, key, voice, rate):
    body = {
        "input": {"text": text},
        "voice": {"languageCode": LANGUAGE, "name": voice},
        "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate, "sampleRateHertz": 24000},
    }
    return base64.b64decode(call("text:synthesize", key, body)["audioContent"])


def list_voices(key):
    voices = call(f"voices?languageCode={LANGUAGE}", key).get("voices", [])
    rows = sorted((v["name"], v.get("ssmlGender", "")) for v in voices)
    print("British English voices (WaveNet voices are inside the free monthly allowance):")
    for name, gender in rows:
        tier = "free tier" if "Wavenet" in name or "Standard" in name else "paid"
        print(f"  {name:32} {gender.lower():8} {tier}")
    return [n for n, _ in rows if "Wavenet" in n]


def main():
    p = argparse.ArgumentParser(description="Turn a Southern Africa Brief script into an MP3.")
    p.add_argument("file", nargs="?", help="text file with the script (default: the clipboard)")
    p.add_argument("--voice", default=DEFAULT_VOICE)
    p.add_argument("--rate", type=float, default=1.0, help="speaking speed, 0.9 is slower, 1.1 faster")
    p.add_argument("--date", default=dt.date.today().isoformat())
    p.add_argument("--voices", action="store_true")
    p.add_argument("--samples", action="store_true")
    a = p.parse_args()
    key = api_key()

    if a.voices:
        list_voices(key)
        return
    if a.samples:
        line = ("Good morning. This is The Southern Africa Brief for Thursday, the 26th of November. "
                "Youth unemployment stands at 47.3 percent.")
        for v in list_voices(key):
            path = os.path.join(DESKTOP, f"sample-{v}.mp3")
            with open(path, "wb") as f:
                f.write(synthesise(line, key, v, a.rate))
        print(f"\nSamples saved on your Desktop as sample-<voice>.mp3")
        return

    if a.file:
        with open(a.file, encoding="utf-8") as f:
            raw = f.read()
    else:
        raw = subprocess.run(["pbpaste"], capture_output=True, text=True).stdout
    text = clean(raw)
    if len(text) < 200:
        sys.exit("The script looks empty or too short. Copy the spoken script first, then run this again.")

    parts = chunks(text)
    audio = b"".join(synthesise(part, key, a.voice, a.rate) for part in parts)
    path = os.path.join(DESKTOP, f"Southern-Africa-Brief-{a.date}.mp3")
    with open(path, "wb") as f:
        f.write(audio)
    words = len(text.split())
    print(f"Saved {path}")
    print(f"{len(text):,} characters, about {words / 150:.1f} minutes, voice {a.voice}, {len(parts)} request(s).")
    print(f"Google's free WaveNet allowance is {FREE_MONTHLY_WAVENET:,} characters a month; "
          f"a full month of episodes uses about 150,000.")


if __name__ == "__main__":
    main()
