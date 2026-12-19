#!/usr/bin/env python3
"""/inter-milan-champions-league/ (growth build, Dec 18, 2026; the rebuild of the page rejected on Nov 28, PR #19).

One page: this season's Champions League results of Inter's MEN'S team with the scorers the editions printed, the Eastern
kickoff, the US listing and the match page, then the matches the latest edition still lists. nd_evergreen.render_ucl
passes itself in as E and the page is built inside a try, so a failure here skips this page and nothing else.

Rules:
  * Every fact is read from data/edition-*.json. No table, no bracket, no future match the latest edition does not list.
  * Men's team only: the result section's first label must be exactly CHAMPIONS LEAGUE and nd_evergreen.score() must read
    the line as Inter's; a paragraph or line that names the women's team is left out (the Nov 28 rejection).
  * Scorers: a result is printed on several mornings; the first printing that carries a scorer line is the one used.
  * No network call, no process; it reads the editions and checks that a match page exists before linking to it.
"""
import datetime, os, re

KEY = 'CHAMPIONS LEAGUE'
LINE = re.compile(r"\d\s*['′’]")   # a minute mark: 77' or 90+5′

def _txt(s):
    return re.sub(r'<[^>]+>', '', s or '')

def printings(E, eds):
    """Every men's Champions League result the editions printed, newest first, each with all of its printings."""
    out = []
    for d in eds:
        bl = d['blocks']; day = datetime.date.fromisoformat(d['date'])
        for i, b in enumerate(bl):
            if b.get('t') != 'section' or 'RESULT' not in E._clean(b.get('head')).upper(): continue
            if E._clean(b.get('meta')).split('·')[0].strip().upper() != KEY: continue
            j = i + 1
            while j < len(bl) and bl[j].get('t') == 'item':
                it = bl[j]; j += 1
                if not E.score(it.get('h3') or ''): continue
                key = E._norm(_txt(it.get('h3')))
                m = next((m for m in out if m['key'] == key and (day - m['first']).days <= 10), None)   # the same score months later is another match
                if m is None:
                    m = {'key': key, 'meta': E._clean(b.get('meta')), 'first': day, 'prints': []}; out.append(m)
                m['prints'].append({'h3': it.get('h3') or '', 'paras': it.get('paras') or [], 'kicker': it.get('kicker') or '', 'n': d['n'], 'date': d['date']})
    return out[::-1]

def detail(m):
    """(printing, scorer line or None, its other paragraphs, its line in capitals) for one result."""
    for p in m['prints']:
        line = next((x for x in p['paras'] if LINE.search(_txt(x)) and _txt(x) == _txt(x).upper()), None)
        if line: break
    else:
        p, line = m['prints'][0], None
    prose = [x for x in p['paras'] if x is not line and 'women' not in _txt(x).lower() and not _txt(x).lower().startswith('scorers and minutes')]
    kick = '' if re.search(r'SERIE A|WOMEN', p['kicker'].upper()) else p['kicker']
    return p, line, prose, kick

def render(E, R, count):
    eds = E.editions()
    if not eds: raise ValueError('no editions')
    latest = eds[-1]; today = datetime.date.fromisoformat(latest['date'])
    res = printings(E, eds)
    played = [r for r in E.match_log(eds).values() if r['comp'] == KEY and not r['women'] and r['date'] < today]
    up = sorted((r for r in E.fixture_rows(latest) if r['comp'] == KEY and not r['women'] and r['date'] and r['date'] >= today), key=lambda r: r['date'])
    if len(res) + len(up) < 3: raise ValueError('fewer than three Champions League matches in the editions')
    t = {'W': 0, 'D': 0, 'L': 0}; gf = ga = 0
    for m in res:
        t[E.score(m['prints'][0]['h3'])] += 1
        s = re.match(r'^(.+?) (\d+)-(\d+) (.+)$', m['key']); a, b = int(s.group(2)), int(s.group(3))
        mine, theirs = (a, b) if s.group(1).strip() == 'inter' else (b, a); gf += mine; ga += theirs
    rec = f'{t["W"]} won, {t["D"]} drawn and {t["L"]} lost, with {gf} goals scored and {ga} conceded'
    def row_of(m):   # the fixtures row of a printed result: the same opponent, played up to four days before the first printing
        o = E._other_side(m['prints'][0]['h3'])
        return next((r for r in played if E._norm(r['name']) == o and 0 <= (m['first'] - r['date']).days <= 4), None)
    def block(m):
        p, line, prose, kick = detail(m); r = row_of(m); when = ''
        if r:
            tv = ', '.join(r['tv'])
            when = (f'<p>Played {E._day(r["date"])}' + (f', kickoff {R.esc(E._clean(r["et_text"]))}' if r['et_text'] else '')
                    + (f' ({R.esc(E._clean(r["cet"]))} in Milan)' if r['cet'] else '') + '. '
                    + (f'US listing: {R.esc(tv)}.' if tv else 'No US listing was printed for it.') + '</p>')
        mp = E.match_path(r) if r and E._matchable(r) else ''
        return (f'<div class="item ev-item"><div class="in"><p class="ev-meta">{R.esc(m["meta"])}</p><h3>{p["h3"]}</h3>'
                + (f'<p>{line}</p>' if line else '<p>No scorer line was printed for this match.</p>') + ''.join(f'<p>{x}</p>' for x in prose) + when
                + (f'<p class="kick">{kick}</p>' if kick else '')
                + f'<p class="go"><a href="/p/edition-{p["n"]}/">Read it in edition No. {p["n"]} · {R.shortdate(p["date"])} →</a>'
                + (f' · <a href="/{mp}/">The match page →</a>' if mp and os.path.exists(f'{mp}/index.html') else '') + '</p></div></div>')
    title = 'Inter Milan Champions League 2026-27'   # 36 characters; 55 with the site name, under the 60 limit
    desc = ('Inter Milan in the Champions League, 2026-27: every result with the scorers and minutes, the kickoff in Eastern time, '
            'the US broadcaster and the next match. Updated every morning by Nerazzurri Daily.')
    faq = []
    if res:
        faq.append(('How have Inter done in the Champions League this season?',
                    f'From the {len(res)} Inter results in the Champions League printed in Nerazzurri Daily this season: {rec}. '
                    f'The latest: {_txt(res[0]["prints"][0]["h3"])}.'))
    if up:
        n = up[0]; et = E._clean(n['et_text']); cet = E._clean(n['cet']); where = 'at home to' if n.get('venue') == 'HOME' else 'away at'
        nxt = (f'Inter’s next Champions League match is {where} {n["name"]} on {E._day(n["date"])}' + (f', kicking off at {et}' if et else '')
               + (f' ({cet} in Milan)' if cet else '') + '. ' + ('US listing: ' + ', '.join(n['tv']) + '.' if n['tv'] else 'No US listing has been published for it yet.'))
        first_next = (f'<div class="in"><table class="sb"><tbody>{"".join(E._row(R, r) for r in up)}</tbody></table></div>'
                      f'<p class="ev-p">{R.esc(nxt)}</p>' + E.match_links(R, up))
    else:
        nk = _txt(detail(res[0])[3]) if res else ''; np_ = res[0]['prints'][0] if res else None
        nxt = (f'The latest edition of Nerazzurri Daily, No. {latest["n"]} of {R.longdate(latest["date"])}, lists no upcoming Champions League match for Inter.'
               + (f' The line printed under the last result on {R.shortdate(np_["date"])} read: {nk}.' if 'NEXT' in nk.upper() else ''))
        first_next = (f'<p class="ev-p">{R.esc(nxt)} A match appears here, with its Eastern kickoff and US listing, the morning an edition lists it. '
                      '<a href="/fixtures/">Every upcoming Inter match is on the fixtures page.</a></p>')
    faq.append(('When is Inter’s next Champions League match?', nxt))
    listed = [r for r in played + up if r['tv']]; tvs = ''
    if len(listed) > 1:
        ch = {}
        for r in listed:
            for c in r['tv']: ch[c] = ch.get(c, 0) + 1
        rk = sorted(ch.items(), key=lambda kv: -kv[1])
        tvs = (f'{rk[0][0]} was on the US listing for ' + ('every one' if rk[0][1] == len(listed) else str(rk[0][1]))
               + f' of the {len(listed)} Inter Champions League matches the editions printed a US listing for this season.'
               + (' Also listed on some dates: ' + ', '.join(f'{c} ({k})' for c, k in rk[1:]) + '.' if rk[1:] else ''))
        faq.append(('What channel is the Champions League on in the USA for Inter matches?', tvs + ' A broadcaster can move a match late, so check your provider on the day.'))
    first = ((E._sec(R, 'This season so far', f'{len(res)} RESULTS IN THE EDITIONS') + f'<p class="ev-p">Inter’s men’s team in the Champions League this season, '
              f'from the {len(res)} results printed in the editions: {rec}.</p>' if res else '')
             + E._sec(R, 'Remaining fixtures', 'EASTERN TIME FIRST, MILAN SECOND') + first_next)
    rest = ((E._sec(R, 'Results', 'NEWEST FIRST · SCORERS AND MINUTES') + ''.join(block(m) for m in res) if res else '')
            + (E._sec(R, 'Where to watch in the US', 'FROM THE DAILY LISTINGS') + f'<p class="ev-p">{R.esc(tvs)} <a href="/{E.WATCH}/">How to watch Inter in the USA, match by match →</a></p>' if tvs else '')
            + E._sec(R, 'Quick answers') + '<div class="ev-faq">' + ''.join(f'<h3>{R.esc(q)}</h3><p class="ev-p">{R.esc(a)}</p>' for q, a in faq) + '</div>'
            + '<p class="fx-note">How to read this page: it covers Inter’s men’s team only. Scores, scorers and minutes are the club’s own match reports, as printed in the edition '
              'linked under each result; the scorer line is shown as printed and names both sides’ scorers. The line in capitals under a result is the one printed that morning, '
              'so a later result overtakes it. Kickoffs and US listings are the ones printed in the daily listings. This page holds no table and no bracket: the editions do not store one.</p>')
    lede = ('Every Champions League result of Inter’s men’s team this season with the scorers, and the remaining fixtures with the kickoff in Eastern time first '
            f'and the US broadcaster. Built from the editions, last updated {R.longdate(latest["date"])}.')
    lds = [E._webpage(R, E.UCL, title, desc, latest['date']),
           {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]
    return E._page(R, E.UCL, title, desc, 'Inter Milan in the Champions League.', lede, first, rest, count,
                   'Every kickoff in your inbox', 'Free · one email a morning with the next match and where to watch it · unsubscribe any time', lds)
