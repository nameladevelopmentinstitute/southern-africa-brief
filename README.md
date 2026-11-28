# The Southern Africa Brief

Namela Development Institute's weekday podcast on education, youth employment and skills, gender equality and digital inclusion in Southern Africa (South Africa first). It is for educators, young people, parents, community organisations and funders.

This repository keeps the show's working files under version control. It is private: nothing here is published.

## How the show is made

1. **Script.** A Claude scheduled task runs at 06:13, Monday to Friday (Africa/Johannesburg). It researches the news, writes the script and saves it as a Claude Doc with a review checklist, the script, and show notes with sources.
2. **Review.** Lethabo checks every script against its review checklist and sources before any audio is made.
3. **Voice.** The current voice is TTSMaker "2538 Gugu" (South African female), pasted in chunks of up to 950 characters. A switch to Google Cloud Text-to-Speech (British WaveNet voice, one MP3 per episode) is prepared but not yet live.
4. **Publish.** The MP3 is uploaded by hand to Spotify for Creators. Nothing is published automatically.

| Day | Format | Length |
|---|---|---|
| Monday | Monday Brief: three biggest stories of the week plus the week ahead | up to 4,800 characters (about 6 minutes) on Gugu |
| Tuesday to Friday | Daily bulletin: three stories and a number to remember | up to 3,700 characters (about 4 minutes) on Gugu |

## Files

| File | What it is | Status |
|---|---|---|
| `prompt-gugu-ttsmaker.md` | The daily-task prompt as currently saved, sized for the Gugu voice | Live |
| `google-version-daily-prompt.txt` | The daily-task prompt for the Google voice, full-length episodes, no paste chunks | Add when uploaded; not yet live |
| `brief_tts.py` | Mac script: turns a spoken script into one MP3 with Google Text-to-Speech, reading the API key from the macOS Keychain | Add when uploaded; not yet tested against Google |
| `.gitignore` | Keeps audio files and keys out of the repository | Live |

## Switching to Google Text-to-Speech (once)

1. In Google Cloud, create a project called `southern-africa-brief`, set up billing and add a budget alert at R0.
2. Enable the **Cloud Text-to-Speech API**.
3. Create an API key restricted to the Text-to-Speech API.
4. Save `brief_tts.py` in `~/SouthernAfricaBrief/`.
5. Store the key in the Keychain (paste it when prompted; nothing shows on screen):

   ```
   security add-generic-password -s google-tts-key -a "$USER" -w
   ```

6. Hear the voice options: `python3 ~/SouthernAfricaBrief/brief_tts.py --samples`
7. Daily: copy the spoken script from the doc, run `python3 ~/SouthernAfricaBrief/brief_tts.py`, upload the MP3.

## Rules

- **Never commit the Google API key** or any other key to this repository, even though it is private. The key lives only in the macOS Keychain.
- Episode MP3s are not stored here; they stay on the Mac and in Spotify for Creators.
- Every episode is labelled in the show notes: "This episode is voiced by AI and written with AI research, reviewed by Lethabo Machabaphala."
- The show is public-facing: no internal strategy, commercial plans or opportunities for Namela or GoTo Communications in scripts.

## Open decisions

- Which brand the show runs under.
- Gugu (South African accent, chunked pasting) or Google (British voice, one MP3, can be automated).
- How many plays per episode would justify keeping the show after the pilot (review in late December 2026).
