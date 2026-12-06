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

## Technical notes

- Plain static HTML/CSS/JS, no build step, no frameworks.
- No third-party resources: system fonts, own CSS (`assets/style.css`) and own JS (`assets/site.js`), no external requests on page load.
- Works without JavaScript (menu stays visible, content is not hidden).
- Add screenshots as `images/*.jpg` (self-hosted) before linking them.

## Preview locally

Open `index.html` in a browser, or run `python -m http.server` in this folder.

## Credits

Seven Kingdoms: Ancient Adversaries (c) Enlight Software and the 7kfans project, licensed under the GPL.
