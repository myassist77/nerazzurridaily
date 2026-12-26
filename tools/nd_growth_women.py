#!/usr/bin/env python3
"""/inter-women/ (growth build, Dec 25, 2026; the Search review's proposal of Dec 17 and Dec 24, 2026).

One page: every edition item whose headline names Inter Women, newest first and grouped by month, each as the edition
printed it (label, headline, paragraphs, source line, date, link to its edition), under the next women's match where the
LATEST edition lists one. nd_evergreen.render_women passes itself in as E and the page is built inside a try, so a
failure here skips this page and nothing else.

Rules:
  * Every fact is read from data/edition-*.json. No league table and no results table: the editions do not store one, and
    a score inside an item's text is often an earlier match's (a preview quotes the last result), so nothing is derived.
  * The next match comes from the latest edition's own listings only. An older listing is never carried forward.
  * The headline must say "Inter Women". Items that cover the women's team together with a youth side stay out, and so
    does an 'Around Serie A' item. The other pages keep leaving the women's team out; nothing here is added to them.
  * A REPORTED item keeps its label, its outlet and its date. No network call, no process.
"""
import datetime, re

MIN_ITEMS = 3

def _txt(s):
    return re.sub(r'<[^>]+>', '', s or '')

def items(E, eds):
    """Every item whose headline names Inter Women, newest first."""
    out = []
    for d in reversed(eds):
        for b in d['blocks']:
            if b.get('t') != 'item': continue
            h3 = E._clean(_txt(b.get('h3')))
            if 'inter women' not in E._norm(h3) or E.AROUND.match(h3): continue
            out.append({'h3': b.get('h3') or '', 'paras': b.get('paras') or [], 'kicker': b.get('kicker') or '',
                        'rep': bool(b.get('rep')), 'n': d['n'], 'date': d['date']})
    return out

def _comp(E, c):
    return re.sub(r"(['’])S\b", r'\1s', E.comp_name(c.replace('’', "'")))

def next_up(E, R, latest):
    """(markup, one sentence) for the women's matches the latest edition lists from its own date on."""
    today = datetime.date.fromisoformat(latest['date'])
    up = sorted((r for r in E.fixture_rows(latest) if r['women'] and r['date'] and r['date'] >= today), key=lambda r: r['date'])
    sb = next((b for b in latest['blocks'] if b.get('t') == 'scoreboard'), None); live = []
    for r in ((sb or {}).get('rows') or []):   # a TODAY or NEXT line of the scoreboard that names the women's team, as printed
        name = E._clean(r.get('name')); line = E._clean(r.get('line'))
        if E._clean(r.get('label')).upper() in ('TODAY', 'NEXT') and 'women' in f'{name} {line}'.lower():
            live.append(' · '.join(x for x in (E._clean(r.get('label')), '' if name.lower() == 'no match' else name, r.get('venue') or '', line) if x))
    board = (f'<p class="ev-p">The scoreboard of the latest edition, No. {latest["n"]} of {R.esc(R.longdate(latest["date"]))}, reads: {R.esc("; ".join(live))}.</p>' if live else '')
    if not up:
        s = (f'The latest edition of Nerazzurri Daily, No. {latest["n"]} of {R.longdate(latest["date"])}, lists no upcoming Inter Women match.')
        if live: return board, f'The scoreboard of the latest edition of Nerazzurri Daily, No. {latest["n"]} of {R.longdate(latest["date"])}, reads: {"; ".join(live)}.'
        return f'<p class="ev-p">{R.esc(s)} A match appears here, with its kickoff in Eastern time, the morning an edition lists it.</p>', s
    n = up[0]; name = re.sub(r'\s*\(?women\)?$', '', n['name'], flags=re.I); et = E._clean(n['et_text']); cet = E._clean(n['cet'])
    where = {'HOME': 'at home to', 'AWAY': 'away at'}.get(n.get('venue'), 'against')
    s = (f'Inter Women’s next listed match is {where} {name} on {E._day(n["date"])}' + (f' in {E._the(_comp(E, n["comp"]))}' if n['comp'] else '')
         + (f', kicking off at {et}' if et else '') + (f' ({cet} in Milan)' if cet else '') + '. '
         + ('US listing: ' + ', '.join(n['tv']) + '.' if n['tv'] else 'No US listing has been published for it.'))
    return (f'<div class="in"><table class="sb"><tbody>{"".join(E._row(R, r) for r in up)}</tbody></table></div><p class="ev-p">{R.esc(s)}</p>' + board), s

def render(E, R, count):
    eds = E.editions()
    if not eds: raise ValueError('no editions')
    its = items(E, eds)
    if len(its) < MIN_ITEMS: raise ValueError('fewer than three Inter Women items in the editions')
    latest = eds[-1]; since = R.longdate(eds[0]['date']).split(', ', 1)[1]
    def block(it):
        lbl = '<span class="ev-lbl r">REPORTED</span>' if it['rep'] else '<span class="ev-lbl">CONFIRMED</span>'
        return (f'<div class="item ev-item{" rep" if it["rep"] else ""}"><div class="in"><p class="ev-meta">{lbl}{R.esc(R.shortdate(it["date"]).upper())} · NO. {it["n"]}</p>'
                f'<h3>{it["h3"]}</h3>' + ''.join(f'<p>{p}</p>' for p in it['paras']) + (f'<p class="kick">{it["kicker"]}</p>' if it['kicker'] else '')
                + f'<p class="go"><a href="/p/edition-{it["n"]}/">Read it in edition No. {it["n"]} →</a></p></div></div>')
    nxt_html, nxt = next_up(E, R, latest)
    first = (E._sec(R, 'Next match', 'EASTERN TIME FIRST, MILAN SECOND') + nxt_html
             + E._sec(R, 'Latest', R.shortdate(its[0]['date']).upper()) + block(its[0]))
    months = {}
    for it in its[1:]:
        months.setdefault(it['date'][:7], []).append(it)
    rest = ''
    for ym, group in months.items():
        y, m = int(ym[:4]), int(ym[5:])
        rest += E._sec(R, f'{R.MONTHS[m - 1]} {y}', f'{len(group)} ' + ('ITEMS' if len(group) != 1 else 'ITEM') + ' · NEWEST FIRST') + ''.join(block(it) for it in group)
    rest += ('<p class="fx-note">How to read this page: it gathers the edition items whose headline names Inter Women, as they were printed. Each item shows what was said '
             'on its date, so a later item can overtake an earlier one, and a preview can quote the score of the match before it. CONFIRMED items are things the club, '
             'a league, a federation or UEFA said on the record; a REPORTED item is a press report that had not been confirmed that morning. Items that cover the women’s team '
             'together with a youth side are in the editions but not here. This page holds no league table and no results table: the editions do not store one. '
             f'The men’s team has its own pages: <a href="/fixtures/">fixtures</a>, <a href="/results/">results</a> and <a href="/{E.UCL}/">the Champions League</a>.</p>')
    title = 'Inter Women: results, fixtures and news'   # 39 characters; 58 with the site name, under the 60 limit
    desc = (f'Inter Women in English: {len(its)} match reports, previews and news items since {since}, newest first, each with its source and date, '
            'and the next match in Eastern time when one is listed. Updated by Nerazzurri Daily.')
    lede = (f'What Nerazzurri Daily has printed about Inter Women since {since}: {len(its)} match reports, previews and news items, newest first, '
            f'each with its source and date. Built from the editions, last updated {R.longdate(latest["date"])}.')
    return E._page(R, E.WOMEN, title, desc, 'Inter Women: results and news.', lede, first, rest, count,
                   'Inter in English, every morning', 'Free · one email a morning, the women’s team included when there is news · unsubscribe any time',
                   [E._webpage(R, E.WOMEN, title, desc, latest['date'])])
