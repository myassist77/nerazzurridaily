#!/usr/bin/env python3
"""Injuries and suspensions by player, for the top of /injuries/ (growth build, Dec 11, 2026).

Why: people search "inter milan injury list" and "injuries and suspensions", and the page was a dated log that made them
read 40 items to learn who is hurt. This module groups the injury items the page already selects by the player they name,
and gathers what the editions said about suspensions. nd_evergreen.render_injuries calls it inside a try: if anything here
fails, or the name rule finds too little, the page stays the dated log it was.

Rules baked in:
  * No squad list is written by hand. A name counts as an Inter player only when an edition has described him as one in
    its own words ("Marcus Thuram, the Inter forward", "Hakan Çalhanoğlu, Inter's deep-lying midfielder"). An item whose
    headline names no such player is left out of the list (it stays in the dated log), so "Parma lose Almqvist" can
    never put an opponent's player here. Names are compared with accents removed.
  * Men's first team only: an item that mentions the women's team is left out, as is an "Around Serie A" item.
  * Nothing is worked out: no return date, no "out" or "fit" verdict. Every entry prints the edition's own headline,
    paragraph, label and source line, and links to the edition.
  * No network call, no process, no file written. It returns HTML strings to nd_evergreen.
"""
import collections, datetime, re, unicodedata

DAYS = 30            # how far back the list and the suspensions section look, in days of editions
MIN_SQUAD = 11       # fewer described Inter players than this in the whole data: the name rule is not trusted
ROLE = r"(?:goalkeeper|defender|center back|center-back|left back|right back|wing-back|wing back|midfielder|winger|forward|striker|captain)s?"
CAP = r"[A-ZÀ-ÖØ-Þ][\w’'-]+"
GLOSS = re.compile(rf"\b({CAP}(?: {CAP}){{1,2}}), (?:(?:the|an|a) Inter|Inter[’']s)(?: [\w-]+){{0,3}}? {ROLE}\b")
SUSP = re.compile(r"\b(suspended|suspension|sent off|red card|bans?|banned)\b", re.I)
NOBODY = re.compile(r"\b(neither|no player|nobody|no one|no inter player)\b", re.I)
WOMEN = re.compile(r"\bwomen\b", re.I)


def fold(s):
    """Lower case with accents removed: 'Çalhanoğlu' -> 'calhanoglu'."""
    return ''.join(c for c in unicodedata.normalize('NFKD', (s or '').replace('ı', 'i')) if not unicodedata.combining(c)).lower()

def _txt(h):
    return re.sub(r'<[^>]+>', '', h or '').replace('\xa0', ' ').replace('&nbsp;', ' ')

def _age(eds, iso):
    return (datetime.date.fromisoformat(eds[-1]['date']) - datetime.date.fromisoformat(iso)).days

def squad(eds):
    """Every player an edition has called an Inter player, from the item paragraphs. Two spellings of one man
    (same surname, same first initial) are one player, shown in his most accented, then most printed spelling."""
    seen = collections.defaultdict(collections.Counter)
    for d in eds:
        for b in d['blocks']:
            if b.get('t') != 'item': continue
            for p in b.get('paras') or []:
                for m in GLOSS.finditer(_txt(p)):
                    f = fold(m.group(1)).split(); seen[(f[-1], f[0][0])][m.group(1)] += 1
    shared = collections.Counter(k[0] for k in seen)
    return [{'name': max(names, key=lambda n: (sum(ord(c) > 127 for c in n), names[n])), 'sur': sur,
             'firsts': {fold(n).split()[0] for n in names}, 'solo': shared[sur] == 1} for (sur, _), names in seen.items()]

def named(text, sq):
    """The squad players a line names, in the order it names them: the surname as a whole word, and the first name too
    where two players share a surname (Lautaro Martínez, Josep Martínez)."""
    f = fold(text); words = re.findall(r"[a-z]+(?:-[a-z]+)*", f)
    hit = [p for p in sq if p['sur'] in words and (p['solo'] or p['firsts'] & set(words))]
    return sorted(hit, key=lambda p: words.index(p['sur']))

def by_player(items, eds, sq):
    """{player name: his injury items, newest first}, players ordered by their newest item. `items` is the page's own list."""
    out = {}
    for it in items:
        if _age(eds, it['date']) >= DAYS or WOMEN.search(_txt(it['h3']) + ' ' + _txt(it['para'])): continue
        for p in named(_txt(it['h3']), sq): out.setdefault(p['name'], []).append(it)
    return out

def suspensions(E, eds, sq):
    """Items of the last DAYS days with a sentence about a suspension, a sending-off or a ban that names an Inter player,
    or that says nobody is suspended. Each keeps only the paragraphs that hold such a sentence."""
    out = []; seen = set()
    for d in reversed(eds):
        if _age(eds, d['date']) >= DAYS: break
        for b in d['blocks']:
            if b.get('t') != 'item': continue
            h3 = _txt(b.get('h3')); paras = b.get('paras') or []
            if E.AROUND.match(h3.strip()) or WOMEN.search(h3 + ' ' + _txt(' '.join(paras))): continue
            said = [p for p in paras if any(SUSP.search(s) and (NOBODY.search(s) or named(s, sq))
                                            for s in re.split(r'(?<=[.!?])\s+', _txt(p)))]
            key = fold(h3 + ' '.join(said))          # a result is printed on several mornings: its newest printing only
            if said and key not in seen:
                seen.add(key); out.append({'h3': b.get('h3') or '', 'paras': said, 'kicker': b.get('kicker') or '', 'rep': bool(b.get('rep')),
                            'n': d['n'], 'date': d['date']})
    return out

def _lbl(it, word=False):
    if word: return 'REPORTED' if it['rep'] else 'CONFIRMED'
    return '<span class="ev-lbl r">REPORTED</span>' if it['rep'] else '<span class="ev-lbl">CONFIRMED</span>'

def _block(R, it, head, paras, anchor='', more=''):
    return (f'<div class="item ev-item{" rep" if it["rep"] else ""}"{anchor}><div class="in"><p class="ev-meta">{_lbl(it)}'
            f'{R.esc(R.shortdate(it["date"]).upper())} · NO. {it["n"]}</p>{head}' + ''.join(f'<p>{p}</p>' for p in paras)
            + (f'<p class="kick">{it["kicker"]}</p>' if it['kicker'] else '')
            + f'<p class="go"><a href="/p/edition-{it["n"]}/">Read it in edition No. {it["n"]} →</a></p>{more}</div></div>')

DATEPART = re.compile(r"^(?:[A-Z]{3,9}\.? \d{1,2}(?:, \d{4})?|UPDATE|UPDATED)$", re.I)

def outlet(it):
    """The source line without its date or an UPDATE tag ('ANSA VIA SKY SPORT ITALIA · DEC 12' -> 'Source: ANSA VIA SKY SPORT ITALIA').
    Every earlier line carries it, because a reported item is never shown without its outlet (Reviewer, Dec 12, 2026)."""
    parts = [x.strip() for x in _txt(it.get('kicker')).split('·')]
    src = ' · '.join(x for x in parts if x and not DATEPART.match(x))
    return f'Source: {src}' if src else 'Source: not given in the edition'

def anchor(name):
    return re.sub(r'[^a-z0-9]+', '-', fold(name)).strip('-')

def players_html(E, R, by):
    """The 'by player' section: a line of jump links, then one entry per player with his newest item in full and his
    earlier items as dated links."""
    n = len(by)
    jump = ', '.join(f'<a href="#{anchor(p)}">{R.esc(p)}</a>' for p in by)
    out = (E._sec(R, 'Injuries by player', f'LAST {DAYS} DAYS OF EDITIONS')
           + f'<p class="ev-p">{n} Inter player{"s have" if n != 1 else " has"} an injury item in the last {DAYS} days of editions: {jump}. '
             'Each entry shows the newest item about him first, with its label, its source and its date. It is what was said that morning: '
             'a player listed here may have returned since, and a return date appears only where the item itself gives one.</p>')
    for p, its in by.items():
        new = its[0]
        older = ('<p class="go">Earlier: ' + '<br>'.join(
            f'{_lbl(it, True)} · {_txt(it["h3"])} · {R.esc(outlet(it))} · <a href="/p/edition-{it["n"]}/">{R.esc(R.shortdate(it["date"]))}, No. {it["n"]}</a>'
            for it in its[1:])
            + '</p>') if its[1:] else ''
        out += _block(R, new, f'<h3>{R.esc(p)}</h3><p><b>{new["h3"]}</b></p>', [new['para']], f' id="{anchor(p)}"', older)
    return out

def suspensions_html(E, R, susp):
    out = E._sec(R, 'Suspensions', f'LAST {DAYS} DAYS OF EDITIONS')
    if not susp:
        return out + f'<p class="ev-p">No edition of the last {DAYS} days says an Inter player is suspended, was sent off or is banned.</p>'
    return (out + '<p class="ev-p">What the editions said about suspensions, bans and players one booking away from one, for Inter’s '
            'men’s team, newest first. A line that says nobody is suspended holds for that match only.</p>'
            + ''.join(_block(R, it, f'<h3>{it["h3"]}</h3>', it['paras']) for it in susp))

def newest_names(by, items, sq, k=3):
    """'Marcus Thuram (reported), Carlos Augusto (confirmed)': the players of the newest k listed items, each with the
    label of his own newest item. For the page description."""
    mine = [it for it in items if any(it is x for its in by.values() for x in its)][:k]; out = []
    for it in mine:
        for p in named(_txt(it['h3']), sq):
            s = f"{p['name']} ({'reported' if by[p['name']][0]['rep'] else 'confirmed'})"
            if p['name'] in by and s not in out: out.append(s)
    return ', '.join(out)
