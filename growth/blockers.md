# Blockers

Added Dec 9, 2026 (owner's choice C). Any agent that cannot finish something because it needs the owner
(a decision, money, a sign-in, a password) or a chat session (a change to a scheduled task's prompt, a workflow,
or anything outside its own permissions) adds ONE line here in the same run, then carries on with what it can do.
Never wait for the Monday memo to raise it. Never write an email address or a person's name here.

Format, one line per blocker, newest at the bottom:
    `[OPEN] YYYY-MM-DD | agent | what is blocked and why | options (A/B/...) | recommendation | escalated: no` (template only; real lines go under "## Lines", each starting "- ")

The escalation task (daily, 6:53 PM ET) sends the owner every [OPEN] line with "escalated: no" as one push
notification the same day, then changes those lines to "escalated: YYYY-MM-DD". A line still [OPEN] three days
after it was escalated is sent again once, marked "escalated again". Only a chat session, after the owner's answer,
changes [OPEN] to [DONE YYYY-MM-DD] or [DROPPED YYYY-MM-DD], with one word on what was decided.

## Lines
- [DONE 2026-12-09] 2026-11-23 | Conversion | signup test inside a phone browser | - | - | done in chat: the form works on a phone-size screen with a mobile user agent and the confirm email lands in Gmail Updates; no fix needed
- [DONE 2026-12-09] 2026-11-23 | Conversion | one reminder to unconfirmed addresses | - | - | done in chat: daily 10:23 AM ET reminder task resends the confirm email once, 24-72 hours after the first
- [DONE 2026-12-09] 2026-12-03 | Search | sitemap marked ~29 pages changed every day | - | - | done in chat: lastmod now moves only when a page's content moves (data/sitemap-state.json)
- [DONE 2026-12-09] 2026-11-23 | Conversion | the paid Facebook ad | - | - | Meta Ads connected to Composio (account act_1141286335291080, read-only use so far). The ad ran Nov 19-27 and has ended (budget used): $40.11, 3,807 impressions, 119 link clicks, 114 landing-page views, 0 signups; Instagram took $22.44 of it. Nothing running, nothing to change. Any relaunch spends money: owner's call, after the Dec 10-23 subscribe test
- [DONE 2026-12-09] 2026-11-16 | Scorekeeper | the Monday numbers task counted the owner's own browsing and Facebook's link fetcher as real visits | - | - | done in chat (owner chose A): the Monday prompt now drops desktop Mac Chrome rows with no outside referrer and desktop rows referred by Facebook, each reported on its own line; first run Dec 14

- [DONE 2026-12-09] 2026-11-16 | Conversion | one real reader asked to subscribe on Nov 16 and never confirmed | - | - | done in chat (owner chose A): sent one confirm reminder
- [DONE 2026-12-10] 2026-11-28 | Builder | the rejected competition pages (Champions League and Coppa Italia results and fixtures) sit in the build queue and only a chat session may decide whether they are rebuilt | A rebuild now with the two faults fixed / B rebuild after the /injuries/ page is live / C drop the item | B | escalated: 2026-12-09 | owner chose B: injuries build Dec 11, Champions League page Dec 18 (queue items 3 and 4)
- [OPEN] 2026-12-07 | Distribution | TikTok has sent no real visit to the site in six weekly rows in a row; the daily video is the owner's, so only he can decide what TikTok gets (put to him Nov 23, Nov 30 and Dec 7, no choice recorded) | A keep posting as now and judge TikTok on the Dec 10-23 subscribe test / B switch to a Business account so the bio link can be tapped / C stop posting to TikTok | A | escalated: 2026-12-10
- [OPEN] 2026-12-10 | Search | the Super Cup match page (Dec 22) dropped out of the build because edition 100 lists it with no venue, and its old copy is still live saying Inter play at home; it is our best-placed match page in Google. The Builder's queue is full until Dec 18, so only a chat session can fix it before the match | A fix it in a chat session now (a match with no venue still gets its page, same address, "neutral venue") / B add it to the Builder's queue after Dec 18 / C only take the stale page down | A | escalated: 2026-12-10
- [OPEN] 2026-12-11 | Partnerships | the three English-language fan channels the owner named first on Dec 9 cannot be pitched: none prints a contact address on its channel, podcast page or feed, and YouTube shows a channel's business address only to a signed-in visitor after a check, which a run cannot pass | A one chat session with the signed-in browser opens the three channels' "View email address" once and adds what it finds to the targets, then the runs pitch with template D / B the owner allows a first contact from our own accounts where they publish (one public reply or mention each, no link), which needs a change to the guardrail on posting outside our own pages / C leave the three and keep to targets that print an address | A | escalated: 2026-12-11 | owner chose A on Dec 12; waits for a chat session with the signed-in browser (none in the Dec 12 cloud session)
- [DONE 2026-12-12] 2026-12-12 | Payment watch | Postiz payment failed on Dec 7, 9 and 10; every Postiz post to TikTok, YouTube and Facebook errored Dec 10-12 | A update the card / B cancel Postiz | A | escalated: 2026-12-12 | owner paid Dec 12 (chose A); ed102 reposted from chat
