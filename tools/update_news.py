#!/usr/bin/env python3
"""Update the News page from the #announcements channel of the Discord server.

Reads release posts ("Changes in vX.Y.Z:" followed by a list), merges new ones
into data/releases.json and rewrites the block between the NEWS:START and
NEWS:END markers in news.html. Existing entries are never overwritten, so
hand-written titles and summaries stay as they are.

Usage:
  DISCORD_BOT_TOKEN=... python3 tools/update_news.py
  python3 tools/update_news.py --from-file messages.json   # offline test

Only the Python standard library is used.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

CHANNEL_ID = '1365929467179958312'          # #announcements
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'releases.json')
PAGE = os.path.join(ROOT, 'news.html')
START, END = '<!-- NEWS:START -->', '<!-- NEWS:END -->'
INDEX = os.path.join(ROOT, 'index.html')
L_START, L_END = '<!-- LATEST:START -->', '<!-- LATEST:END -->'

HEAD = re.compile(r'^[\W_]*(?:some of the )?changes in (v?\d+(?:\.\d+)+)\b.*$', re.I | re.M)
URL_ONLY = re.compile(r'^\s*<?https?://\S+>?\s*$')
BULLET = re.compile(r'^\s*(?:[-*+•●]|\d+[.)])\s+')


def clean(text):
    text = re.sub(r'[*_`~]{1,3}', '', text)          # strip simple markdown
    text = re.sub(r'<[@#]!?&?\d+>', '', text)        # mentions
    return re.sub(r'\s+', ' ', text).strip()


def parse_message(msg):
    """Return a release dict for a release post, otherwise None."""
    content = msg.get('content') or ''
    m = HEAD.search(content)
    if not m:
        return None
    version = m.group(1)
    if not version.lower().startswith('v'):
        version = 'v' + version
    intro_lines = [l for l in content[:m.start()].splitlines() if l.strip() and not URL_ONLY.match(l)]
    items = []
    for line in content[m.end():].splitlines():
        if not line.strip() or URL_ONLY.match(line):
            continue
        item = clean(BULLET.sub('', line))
        if item and item != ',':
            items.append(item)
    if not items:
        return None
    return {
        'version': version,
        'date': (msg.get('timestamp') or '')[:10],
        'title': '',
        'summary': clean(' '.join(intro_lines)),
        'changes': items,
    }


def fetch_messages(token):
    url = f'https://discord.com/api/v10/channels/{CHANNEL_ID}/messages?limit=100'
    req = urllib.request.Request(url, headers={
        'Authorization': f'Bot {token}',
        'User-Agent': 'DiscordBot (https://github.com/MegasXristos/7k-ambition-site, 1.0)',
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'Discord API error {e.code}: check bot access to the channel and the token secret.')


def version_key(v):
    return tuple(int(x) for x in re.findall(r'\d+', v['version']))


def render(releases):
    out = []
    for r in sorted(releases, key=lambda r: (r['date'], version_key(r)), reverse=True):
        title = f" — {html.escape(r['title'])}" if r.get('title') else ''
        lis = ''.join(f'<li>{html.escape(c)}</li>' for c in r['changes'])
        summary = f"<p>{html.escape(r['summary'])}</p>" if r.get('summary') else ''
        out.append(
            f'  <article class="news-item reveal"><div class="news-meta">{html.escape(r["date"])} · Infiltrator</div>'
            f'<h3>{html.escape(r["version"])}{title}</h3>{summary}'
            f'<details><summary>Changes in {html.escape(r["version"])}</summary><ul class="feature-list">{lis}</ul></details></article>')
    return '\n'.join(out)


def render_latest(releases):
    r = sorted(releases, key=lambda r: (r['date'], version_key(r)), reverse=True)[0]
    title = f" — {html.escape(r['title'])}" if r.get('title') else ''
    summary = f"<p>{html.escape(r['summary'])}</p>" if r.get('summary') else ''
    return (
        '  <div class="latest-box reveal"><div>'
        '<div class="latest-label">Latest release</div>'
        f'<div class="latest-ver">{html.escape(r["version"])}{title}<span>{html.escape(r["date"])}</span></div>'
        f'{summary}</div>'
        '<div class="btn-row"><a class="btn-gold" href="news.html">What\'s new</a></div></div>')


def update_latest(releases):
    with open(INDEX, encoding='utf-8') as f:
        page = f.read()
    a, b = page.find(L_START), page.find(L_END)
    if a < 0 or b < 0:
        return False                       # start page has no markers: skip
    new = page[:a + len(L_START)] + '\n' + render_latest(releases) + '\n  ' + page[b:]
    if new != page:
        with open(INDEX, 'w', encoding='utf-8') as f:
            f.write(new)
    return new != page


def update_page(releases):
    with open(PAGE, encoding='utf-8') as f:
        page = f.read()
    a, b = page.find(START), page.find(END)
    if a < 0 or b < 0:
        sys.exit('news.html has no NEWS:START / NEWS:END markers.')
    new = page[:a + len(START)] + '\n' + render(releases) + '\n  ' + page[b:]
    if new != page:
        with open(PAGE, 'w', encoding='utf-8') as f:
            f.write(new)
    return new != page


def main():
    if '--from-file' in sys.argv:
        with open(sys.argv[sys.argv.index('--from-file') + 1], encoding='utf-8') as f:
            messages = json.load(f)
    else:
        token = os.environ.get('DISCORD_BOT_TOKEN')
        if not token:
            sys.exit('DISCORD_BOT_TOKEN is not set.')
        messages = fetch_messages(token)

    with open(DATA, encoding='utf-8') as f:
        releases = json.load(f)
    known = {r['version'].lower() for r in releases}

    found = [r for r in map(parse_message, messages) if r]
    new = [r for r in found if r['version'].lower() not in known]
    releases.extend(new)

    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(sorted(releases, key=lambda r: (r['date'], version_key(r)), reverse=True), f, indent=1, ensure_ascii=False)
        f.write('\n')
    changed = update_page(releases)
    changed = update_latest(releases) or changed
    print(f'{len(messages)} messages read, {len(found)} release posts found, '
          f'{len(new)} new ({", ".join(r["version"] for r in new) or "none"}); page changed: {changed}')


if __name__ == '__main__':
    main()
