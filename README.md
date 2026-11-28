# The Southern Africa Brief

A weekday podcast from Namela Development Institute on education, youth employment and skills, gender equality and digital inclusion in Southern Africa (South Africa first). It is for educators, young people, parents, community organisations and funders.

Researched and written with AI for Namela Development Institute, and voiced by AI.

- **Listen on Spotify:** https://open.spotify.com/show/4hYv7smTJh9XkWWkEXHKwx
- **Website:** https://gotocomm.github.io/southern-africa-brief/
- **Podcast feed (RSS):** https://gotocomm.github.io/southern-africa-brief/feed.xml

This repository holds the show's reference files: the prompts that write each episode, the publishing pipeline and an optional Mac voice script. The live episodes, audio and feed are built and published from the website repository above.

## How an episode is made

1. **06:13 each weekday (South African time):** a Claude scheduled task researches the day's news from primary and trusted sources and writes the script.
2. **About 06:20:** GitHub Actions turns the script into audio with a South African English voice, updates the feed and the website.
3. **Spotify and other podcast apps** pick up the new episode from the feed.

| Day | Format | Length |
|---|---|---|
| Monday | Monday Brief: the three biggest stories of the week and the week ahead | about 10 minutes |
| Tuesday to Friday | Daily bulletin: three stories and a number to remember | about 5 minutes |

## Files

| Path | What it is |
|---|---|
| `github-pages-pipeline/` | The publishing pipeline: build script, GitHub Actions workflow, `podcast.json` show settings, episode format and cover art (1400 by 1400 pixels). The workflow here is a reference copy and does not run from this folder. |
| `github-pages-pipeline/cover.jpg` | Podcast artwork for Spotify, Apple Podcasts and others. |
| `github-pages-pipeline/podcast.json` | Show title, author, description, category, language and voice. |
| `github-pages-pipeline/EPISODE_FORMAT.md` | How an episode script file must be laid out. |
| `google-version-daily-prompt.txt` | Daily writing prompt for full-length episodes (Google voice version). |
| `prompt-gugu-ttsmaker.md` | Earlier daily writing prompt, sized for the free TTSMaker voice. |
| `brief_tts.py` | Optional Mac script that turns a script into one MP3 with Google Cloud Text-to-Speech. The API key is read from the macOS Keychain and never stored in this repository. |

## Spotify listing details

- **Show:** The Southern Africa Brief
- **Author:** Namela Development Institute
- **Country:** South Africa
- **Language:** English
- **Category:** News & Politics (Daily News, News)

## Editorial rules

- Every figure, date, quote and name comes from a page that was opened and read; anything that cannot be confirmed is left out.
- Neutral on party politics.
- Stories involving a named private person, a child, a court case or an allegation are cut or held back.
- No presenter is named in scripts, titles or descriptions.

## Security

Never commit API keys, passwords or tokens to this repository. It is public.
