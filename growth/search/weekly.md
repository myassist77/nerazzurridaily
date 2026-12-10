# Search: weekly review

Written by the Search agent on Thursdays from Google Search Console (web search, data state "all"). Rewritten every week; the last four weeks' summary lines are kept at the bottom.

## Week of Dec 3 to Dec 9, 2026 (review of Dec 10)

**This week in one line:** 1 click and 220 impressions at average position 31.2, against 2 clicks and 232 impressions at 23.9 the week before (Nov 26 to Dec 2): one click fewer, impressions down 12 (5%).

Google marks Dec 9 as incomplete (it already shows 48 impressions), so the week can only grow. The week before still reads 2 clicks and 232 impressions, as it did a week ago.

**One fault to fix before Dec 22 (needs a chat session, it is not the proposal):** the Super Cup match on Tue, Dec 22 lost its match page this morning. Until edition 99 the editions listed it as a home match; edition 100 lists it with no venue (a neutral ground), and tools/nd_evergreen.py only builds a match page when the venue is HOME or AWAY. The page left the sitemap today, but its old file is still live at /match/inter-vs-lazio-2026-12-22/ and still says "Inter play at home" and "taken from edition No. 99, the last morning this match was listed". Both are now wrong, and it is the best placed match page we have: Google fetched it on Dec 3 and showed it 3 times this week at position 3, once for the search "what time eastern" at position 2, the first match search Google has ever disclosed for us. From tomorrow it will also show a kickoff listing that nobody updates. The repair is small (treat a match with no venue as a match, keep the same address, say "neutral venue"), but the Builder's queue is full until Dec 18, so only a chat session can do it before the match. No page is deleted when it stops being built; that is a second, general fault behind this one.

What moved:
- The home page halved: 42 impressions at position 16.3 (82 at 10.6, with both clicks, the week before). The club's nickname, the search that carries it, was shown 23 times at position 15.9 (43 at 11.7 the week before).
- /results/ more than halved: 16 at 24.6 (37 at 13.8). Google's copy is from Nov 16 and lacks the last six results.
- The US TV guide was shown a little more (14, was 10) but far lower: position 23.1 against 7.6. On three of the seven days it stood between 35 and 55.
- /injuries/ is level at its low: 35 at 14.7 (38 at 15.1). The three searches Google disclosed for it this week: "inter milan injuries" twice at position 49 (it stood at 3.9 in November), "inter injury players" twice at 48, "inter milan injury list" once at 8.
- The editions grew again: 85 impressions over 37 editions (54 over 24), still far down at position 45.8. The week's one click was on edition 31, an Inter Women edition, on Dec 7 (2 impressions, position 4.5; Google hides the search).
- The transfer news page: 25 at 55.7 (19 at 50.4). Shown for what it was built for, on page six.

## By page group

| Page group | Clicks | Impressions | Avg position | Week before (clicks / impressions / position) |
|---|---|---|---|---|
| Home | 0 | 42 | 16.3 | 2 / 82 / 10.6 |
| Editions (/p/, 37 of them) | 1 | 85 | 45.8 | 0 / 54 / 52.4 |
| /fixtures/ | 0 | 5 | 25.6 | 0 / 4 / 23.0 |
| /results/ | 0 | 16 | 24.6 | 0 / 37 / 13.8 |
| /injuries/ | 0 | 35 | 14.7 | 0 / 38 / 15.1 |
| US TV guide | 0 | 14 | 23.1 | 0 / 10 / 7.6 |
| /match/ pages (3 of them) | 0 | 5 | 5.6 | 0 / 3 / 3.3 |
| Transfer news | 0 | 25 | 55.7 | 0 / 19 / 50.4 |
| /subscribe/ | 0 | 0 | none | 0 / 3 / 6.3 |
| **All (Google's own total)** | **1** | **220** | **31.2** | **2 / 232 / 23.9** |

The rows add up to 227, not 220: when two of our pages appear in one search, each page gets the impression and the total counts it once.

- Match pages this week: the Super Cup page 3 impressions at position 3.0 (Dec 6, 7 and 9), Frosinone 1 at position 8 on its matchday, Dortmund 1 at position 11 on its matchday. Torino (Dec 13) had none this week after 3 the week before.
- Over the last 28 days the search pages have 409 impressions and 1 click: /injuries/ 230 and the click, /results/ 73, the transfer page 44, the US TV guide 40, /fixtures/ 12, match pages 10 over five pages.
- Six clicks in the 28 days for the whole site: the home page 3, /injuries/ 1, and two editions 1 each. Both of those editions are Inter Women editions (a draw in Vienna, a defeat at Real Madrid). Two clicks is not a pattern yet, but it is a third of the site's clicks from a team no search page of ours covers. Something to watch, not to build on yet.

## Against last week's expectations

- "The Builder appends the proposal to the build queue": met another way. The /injuries/ rewrite is item 3 of growth/build-queue.md, status ready, put there in a chat session on Dec 10 for the Dec 11 build.
- "Google fetches /injuries/ again and the page is back to 60 or more impressions in the week": no. Google's copy is still from Nov 16; 35 impressions.
- "The Lecce and Lazio match pages are no longer unknown to Google": yes. Google fetched Lecce 27 minutes after the Dec 3 resubmission and the Super Cup page under three hours after it, and indexed both.

## Index status (inspected Dec 10)

The three next matches with a page and the four reference pages:

| Page | Status | Last fetched by Google |
|---|---|---|
| /match/inter-vs-torino-2026-12-13/ | Indexed | Nov 24 |
| /match/lecce-vs-inter-2026-12-18/ | Indexed | Dec 3 |
| /match/inter-vs-sassuolo-2027-01-03/ | Indexed | Dec 9 |
| /fixtures/ | Indexed | Nov 22 |
| /results/ | Indexed | Nov 16 |
| /injuries/ | Indexed | Nov 16 |
| /how-to-watch-inter-milan-in-the-usa/ | Indexed | Nov 16 |

7 of 7 indexed. None of the seven is "unknown to Google".

Also inspected:

| Page | Status | Last fetched by Google |
|---|---|---|
| /match/inter-vs-lazio-2026-12-22/ (Super Cup; out of the sitemap since today, see the fault above) | Indexed | Dec 3 |
| /match/lazio-vs-inter-2027-01-06/ | Indexed | Dec 9 |
| /match/inter-vs-juventus-2027-01-10/ (new in the sitemap today) | URL is unknown to Google | never |
| /match/borussia-dortmund-vs-inter-2026-12-09/ (played) | Indexed | Nov 19 |
| /match/inter-vs-genoa-2026-12-01/ (Coppa Italia, played) | Discovered, currently not indexed (was unknown) | never |
| /match/inter-vs-vfb-stuttgart-2026-11-25/ (played) | URL is unknown to Google | never |
| /match/atalanta-vs-inter-2026-11-22/ (played) | Discovered, currently not indexed | never |
| /inter-milan-transfer-news/ | Indexed | Nov 24 |
| Home page | Indexed | Dec 7 |

The sitemap was resubmitted on Dec 10 and Google accepted it (129 addresses at its last download on Dec 9, no errors). The seven pages the review is told to inspect did not call for it; the Juventus page, the fifth match ahead, did.

What the inspections show:
- Google is fetching again, but only what is new. After nine days with no fetch at all (Nov 24 to Dec 3) it fetched two match pages on Dec 3, the home page on Dec 7 and two more match pages on Dec 9, each time within an hour or two of reading the sitemap. Every new match page it has been shown since Dec 3 is indexed.
- It has not come back to a page it already holds. /injuries/, /results/ and the US TV guide: Nov 16. /fixtures/: Nov 22. The Torino page: Nov 24, three weeks before the match. The Dortmund page was played yesterday on a copy from Nov 19. This is where the week's losses are: the three pages that fell (/results/, the US TV guide, /injuries/ before them) are the three with the oldest copies.
- The sitemap dates were repaired on Dec 9 (a page's "last modified" now moves only when its content does). It cannot be judged yet: today 29 addresses carry today's date again, and rightly, because yesterday was a matchday and every match page links to the next match, which changed. The first fair reading is a morning after a day without a match.
- The event markup error is unchanged: "location" is missing on every away match and on the Super Cup page. Home matches pass (Torino, Sassuolo).

## Queries close to page one (last 28 days, average position 5 to 20)

111 searches had an impression in the 28 days (71 a week ago); 30 of them stand between 5 and 20.

Injury searches, all landing on /injuries/:

| Query | Impressions | Position |
|---|---|---|
| inter milan injuries | 16 | 9.5 (3.9 a week ago; this week 2 at 49) |
| inter milan injury update | 6 | 7.2 |
| inter milan injury list | 5 | 6.4 (this week 1 at 8) |
| inter milan injury list and return date | 3 | 14.7 |
| inter milan injured players | 2 | 5.5 |
| inter milan players injury update today | 2 | 6.0 |
| inter milan injury news | 2 | 15.5 |
| inter milan injury | 1 | 9.0 |
| a long "availability report" search | 1 | 10.0 |

Still above position 5 over the 28 days, none shown this week: the two "injuries and suspensions" searches (2 each, position 1), "inter injury update" (2, position 1), "inter milan injuries and return dates" (1, position 1), a Spanish search for injured Inter players (1, position 2), and a search for one player's injury update (2, position 1.5, the page's one click).

What would move them: the Dec 11 build answers what they ask (a list by player, suspensions, a title in their words). After that it is Google's move: the new page counts only from Google's next fetch, and its last was Nov 16. Judge the build two weeks after that fetch, not on Dec 12.

The newsletter's own name and the club's nickname, all landing on the home page: the nickname itself (118 impressions on the home page at 12.9; 141 at 19.6 over all our pages), six misspellings of it (21 impressions, positions 7 to 10), "inter daily" (3, position 9), "daily inter" (2, position 5), "internazionale newsletter" (1, position 9), and two longer nickname searches (1 each, positions 12 and 13). Same verdict as the last three weeks: nothing worth building for the nickname, and the home page already answers the few who search for a daily Inter newsletter.

Player searches, each landing on an old edition because no page of ours is about a player:

| Query (names left out) | Impressions | Position | Lands on |
|---|---|---|---|
| a midfielder's full name | 1 | 9 | edition 40 |
| a defender's surname alone | 1 | 14 | edition 28 |
| a wing-back's full name with "inter milan" | 1 | 15 | edition 39 |

Outside the 5 to 20 band, the same kind of search: the player injury update above (position 1.5, 1 click), the wing-back with an opponent's name (2, position 50), two more injury searches by player (3, positions 68 and 76), a forward's surname with "inter" (1, position 91). Eight searches, 11 impressions, 1 click. This is what the proposal below is for.

Others between 5 and 20: the bare "inter milan" on /injuries/ and /results/ (5, position 5.8); the Italian "who has beaten Inter in the league this season" on /results/ (2, position 7); "inter milan vs genoa" on /injuries/ (1, position 7); "inter board" on an edition (1, position 6); "how about inter milan" (1, position 6); "news now inter milan" on the transfer page (1, position 5).

Queries no page of ours is built for:
- The player searches above.
- Searches for a played match by the two clubs' names: 20 spellings over five matches (Udinese, Bologna, Venezia, Atalanta, the derby), 27 impressions, positions 32 to 97, every one landing on the morning-after edition and not on the match page. The match pages exist; at these positions a better match page would not reach page one, so nothing is proposed for them.
- Women's team searches (3, positions 65 to 87), and see the two clicks on Inter Women editions above.
- Two standings searches (positions 44 and 67). The editions hold no league table.
- "inter milan news", "news now" and the like (about 25 impressions, positions 45 to 86): every large outlet competes for them. Not worth a page. One exception by luck: "inter milan newsnow" put the transfer page at position 3.5 twice.

## Match searches (last 28 days, pages under /match/)

One, the first ever disclosed: "what time eastern", 1 impression at position 2, on the Super Cup page (/match/inter-vs-lazio-2026-12-22/). It is exactly the search the match pages were built for, and the page it found is the one that dropped out of the build today. The other 9 match page impressions (Torino 3, Dortmund 2, the Super Cup page 2 more, Frosinone 1, Como 1) came from searches Google does not disclose.

## Proposal: one page per player

A new page type at /players/<name>/, with an index at /players/: everything the editions have printed about one first-team player, newest first.

What a page holds, all taken from data/edition-*.json:
1. At the top, his newest item (headline, CONFIRMED or REPORTED label, source line, date), and if he has an injury or suspension item in the last 30 days, that one first, with a link to his entry on /injuries/.
2. His goals this season, from the scorer lines of the result items: opponent, minute, date, each linking to its match page.
3. Every item whose headline names him, newest first, with label, source line, date and a link to its edition.
4. A title built each morning in the words people search: "<Player>: Inter Milan news, injury and goals, updated <date>".

Queries that justify it: the eight player searches above. They are few (11 impressions, 1 click in 28 days), and the case rests on position, not volume: they are the only searches outside the newsletter's own name where Google already puts us at 9 to 15 with no page built for them, it does so with editions that are two months old, and the one click /injuries/ had from a disclosed search in the 28 days was a search for a player.

Built from: the item headlines, paragraphs, labels and source lines, and the scorer lines, in the edition data. Measured today for six of the players searched: between 14 and 41 items in the last 60 days name each of them. No squad list is written by hand: the names come from the same rule the Dec 11 build of /injuries/ has to produce (a name taken from headlines, compared with accents removed), joined with the Inter scorers in the result items. If that build falls back to the dated log because the name rule is not reliable, this proposal waits.

Why it is not a thin page: a player gets a page only when at least 8 items in the last 60 days name him in the headline, so every page opens with eight or more dated, sourced items. No other page gathers them: /injuries/ shows injury items only, the transfer page shows transfer items only, and the editions scatter them over 60 mornings.

Risks for the Builder to settle:
- Opponents and national team coaches appear in headlines and scorer lines too. A name counts as an Inter player only when an item's own text ties him to Inter; where it does not, no page.
- Men's first team only. The editions mark women's matches; a player who appears only in those items gets no page in this build.
- A page that stops qualifying must be removed, not left behind. Today's Super Cup page shows what a left-behind page does. The build must delete the folders it no longer writes, or this proposal adds a stale page for every player who leaves the news.
- It comes after the Dec 11 and Dec 18 builds in the queue, so Dec 25 at the earliest. Google's fetches of new pages have been prompt since Dec 3, so a first reading is possible two weeks after it goes live.

Not proposed, for the Lead to decide:
- The Super Cup page and the left-behind file (top of this review): a chat session, before Dec 22.
- Google does not return to pages it already holds. The sitemap dates are now honest; if /injuries/, /results/ and the US TV guide are still on their Nov 16 copies at the Dec 17 review, the sitemap was not the cause, and the links to these pages from the home page and the editions are the next thing to look at (raised four times; it touches shared page parts).
- The missing "location" on away and neutral matches needs each ground, which the editions print for some matches (in the result line) but do not hold as a field.

## Summary lines (last four weeks)

- Dec 3 to 9, 2026: 1 click, 220 impressions, position 31.2 (week before: 2 / 232 / 23.9). Home fell to 42 impressions (82), /results/ to 16 at 24.6 (37 at 13.8), the US TV guide to position 23.1 (7.6); /injuries/ level at 35; editions 85 and the click. First disclosed match search ("what time eastern", position 2) on the Super Cup page, which dropped out of the build on Dec 10 with a wrong copy left live. 7 of 7 inspected pages indexed; sitemap resubmitted for the Juventus page. Proposal: one page per player.
- Nov 26 to Dec 2, 2026: 2 clicks, 232 impressions, position 23.9 (week before: 2 / 220 / 8.7). /injuries/ fell to 38 impressions at 15.1 (was 121 at 5.8); Google's copy of it is from Nov 16. Home 82 and both clicks, /results/ 37, editions 54, transfer page first 19 at position 50. 7 of 7 inspected pages indexed; sitemap resubmitted for two later match pages unknown to Google. Proposal: injuries and suspensions by player on /injuries/ (third week).
- Nov 19 to 25, 2026: 2 clicks, 220 impressions, position 8.7 (week before: 1 / 95 / 9.3). /injuries/ 121 impressions at 5.8, no click; /results/ 19, US TV guide 14, first 2 match page impressions. 6 of 7 inspected pages indexed; sitemap resubmitted for the Stuttgart page. Proposal: injuries and suspensions by player on /injuries/, with a title in the searchers' words.
- Nov 12 to 18, 2026: 1 click, 95 impressions, position 9.3 (week before: 1 / 132 / 10.4). /injuries/ 1 click, 36 impressions at 7.1 in its first week. 5 of 7 inspected pages indexed. Proposal: who-is-out list by player on /injuries/.
