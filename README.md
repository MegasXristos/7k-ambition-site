# Seven Kingdoms: Ambition — Website

Static website for **Seven Kingdoms: Ambition**, an enhanced community fork of *Seven Kingdoms: Ancient Adversaries*.

Project: https://sourceforge.net/projects/seven-kingdoms-ambition/

## Pages

| File | Content |
|---|---|
| `index.html` | Home: overview, highlights, community |
| `features.html` | Complete feature list |
| `download.html` | Download, system requirements, music, languages |
| `news.html` | Release announcements |
| `community.html` | Discord, forum, bug tracker, wiki, source |
| `build.html` | Building from source |
| `play.html` | Create a lobby account (talks to the lobby server API) |

## Technical notes

- Plain static HTML/CSS/JS, no build step, no frameworks.
- No third-party resources: system fonts, own CSS (`assets/style.css`) and own JS (`assets/site.js`), no external requests on page load.
- Works without JavaScript (menu stays visible, content is not hidden).
- Add screenshots as `images/*.jpg` (self-hosted) before linking them.
- `play.html` needs JavaScript: it calls the lobby API at `https://lobby.7k-ambition.com` (`/api/register`, `/api/login`, `/api/games`, …) to register and log in. The server code is in a separate repository: https://github.com/MegasXristos/7k-ambition-lobby

## Automatic news

A GitHub Action (`.github/workflows/update-news.yml`) runs daily and on demand. It reads release posts from the `#announcements` channel of the Discord server with a read-only bot (`tools/update_news.py`), adds new releases to `data/releases.json` and rewrites the news block in `news.html`.

- A release post is recognised by a line like `Changes in v3.2.15:` followed by a list.
- Existing entries are never overwritten, so titles and summaries can be edited by hand in `data/releases.json`.
- Needs the repository secret `DISCORD_BOT_TOKEN`.
- Manual run: *Actions → Update news from Discord → Run workflow*.
- Offline test: `python tools/update_news.py --from-file messages.json`.

## Preview locally

Open `index.html` in a browser, or run `python -m http.server` in this folder.

## Credits

Seven Kingdoms: Ancient Adversaries (c) Enlight Software and the 7kfans project, licensed under the GPL.
