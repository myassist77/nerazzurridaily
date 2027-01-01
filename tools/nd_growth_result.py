#!/usr/bin/env python3
"""A played match page becomes a result page (growth build, Jan 1, 2027).

Why: searches that name the two clubs of a played match ("atalanta inter", "inter bologna") had 125 impressions in 28
days and every one landed on a dated edition at positions 40 to 60. The match page already printed the result, but under
a pre-match title ("kickoff time in Eastern and US TV channel") that it kept for ever. From the morning a result is
printed, this module gives the page the words people then search for. No new address; an upcoming match page is untouched.

nd_evergreen.render_match calls words() inside a try, only for a played match whose printed result it has found. If
anything here raises, the page is built exactly as before, with its present title.

Rules baked in:
  * Nothing is written by hand or worked out. The score line, the scorers line and the standing line are the ones the
    edition printed, character for character; no winner is named and no goal is counted.
  * Men's first team only. The score line must read as an Inter men's result (nd_evergreen.score) and its other side
    must be the opponent of the fixture row, so a women's result or another club's can never reach the page.
  * The title is 60 characters at most before the site name. It drops the competition, then the word "scorers", to fit;
    when nothing fits, the page keeps its present title.
  * "Also in that edition" lists a headline only when it names the opponent as the fixture row spells it, whole words,
    accents removed. Each line keeps its CONFIRMED or REPORTED label and the edition's own source line (outlet and
    date). An item about the women's team, an "Around Serie A" item and a score line are left out.
  * No network call, no process, no file written. It returns strings to nd_evergreen.
"""
import html, re, unicodedata

LIMIT = 60
MINUTE = re.compile(r"\d+(?:\+\d+)?\s*['’′]")
WOMEN = re.compile(r'\bwomen\b', re.I)


def _txt(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h or '')).replace('\xa0', ' ').strip()

def fold(s):
    """Lower case with accents removed: 'Çalhanoğlu' -> 'calhanoglu'."""
    return ''.join(c for c in unicodedata.normalize('NFKD', (s or '').replace('ı', 'i')) if not unicodedata.combining(c)).lower()

def scorers(x):
    """The line of the printed result that carries the minutes ("ESPOSITO 16′ · ELMAS 35′"), as printed, or ''."""
    for p in x.get('paras') or []:
        t = _txt(p)
        if MINUTE.search(t) and t == t.upper(): return t
    return ''

def title(line, comp, md, has_scorers):
    tail = 'result and scorers' if has_scorers else 'result'
    for t in ([f'{line}: {tail} ({comp}, {md})'] if comp else []) + [f'{line}: {tail} ({md})', f'{line}: result ({md})']:
        if len(t) <= LIMIT: return t
    raise ValueError(f'no result title of {LIMIT} characters or fewer for {line!r}')

def others(E, R, r, x, eds):
    """The other items of the edition that carried the result whose headline names the opponent: label, headline, source line."""
    d = next((d for d in eds if d['n'] == x['n']), None); opp = fold(r['name'])
    if not d or not opp: return ''
    rows = []
    for b in d['blocks']:
        if b.get('t') != 'item': continue
        h = _txt(b.get('h3')); body = ' '.join(_txt(p) for p in b.get('paras') or [])
        if not h or re.match(r'^.+ \d+\s*[‐-―−-]\s*\d+ .+$', h) or E.AROUND.match(h) or WOMEN.search(h + ' ' + body): continue
        if not re.search(rf'(?<![a-z0-9]){re.escape(opp)}(?![a-z0-9])', fold(h)): continue
        src = _txt(b.get('kicker'))
        if b.get('rep') and not src: continue          # a reported item with no outlet line is never listed
        rows.append(('REPORTED' if b.get('rep') else 'CONFIRMED') + f' · {R.esc(h)}' + (f' · {R.esc(src)}' if src else ''))
    if not rows: return ''
    return (E._sec(R, 'Also in that edition', f'NO. {x["n"]} · {R.shortdate(x["date"]).upper()}')
            + f'<p class="ev-p">The other items of edition No. {x["n"]} whose headline names {R.esc(r["name"])}, headline only. '
              'REPORTED means a press report that had not been confirmed that morning.</p><p class="ev-p">' + '<br>'.join(rows)
            + f'<br><a href="/p/edition-{x["n"]}/">Read them in edition No. {x["n"]} →</a></p>')

def words(E, R, r, x, eds, pair, day, comp, where, when):
    """The title, description, headline, opening paragraph and extra quick answer of a played match page, plus the
    'Also in that edition' block. Raises when the printed line is not this match's result or no title fits."""
    line = _txt(x['h3'])
    if E.score(x['h3']) is None or E._other_side(x['h3']) != E._norm(r['name']):
        raise ValueError(f'the printed line {line!r} is not the result of Inter against {r["name"]}')
    sc = scorers(x); stand = _txt(x.get('kicker')); n = x['n']
    md = f"{E.MONTH3[r['date'].month - 1]} {r['date'].day}"
    t = title(line, comp, md, bool(sc))
    tag = f' ({comp}, {day})' if comp else f' ({day})'
    desc = f'{line}{tag}.' + (f' {sc}.' if sc else '') + (f' {stand}.' if stand else '') + ' From Nerazzurri Daily.'
    lede = (f'{R.esc(line)}. Inter played {R.esc(where)} on {R.esc(when)}. The score' + (', the scorers' if sc else '')
            + f' and the note below are as printed in <a href="/p/edition-{n}/">edition No. {n}</a> on {R.esc(R.shortdate(x["date"]))}.')
    faq = (f'What was the score of {pair}?', f'{line}{tag}.' + (f' As printed in edition No. {n} of Nerazzurri Daily: {sc}.' if sc else ''))
    return {'title': t, 'desc': desc, 'h1': t.split(' (')[0] + '.', 'lede': lede, 'faq': faq, 'others': others(E, R, r, x, eds)}
