# Roadmap

Open work, newest planning first. This is the single forward-looking list — `CHANGELOG.md`
records what happened, this records what has not. When an item ships, move a line to the
changelog and delete it here rather than leaving a checked box behind.

Last reviewed **2026-12-02**.

---

## Where things stand

### Next session: start here (written 2026-12-02, after the 12-01 workshop)

1. **The 2026-12-01 workshop is in end to end** (see the changelog): 11 documents and summaries,
   TelVue `1071158` on YouTube (id in the changelog) with captions and 35 chapters, the transcript in
   D1, and Facebook notes on the Desktop (source `facebook/2026-12-01.md`). **Owner's steps:** post the
   12-01 notes, and the 11-17 notes, which were never published (not in the group's published or
   scheduled content on 2026-12-02; source `facebook/2026-11-17.md`, its caveat updated on 12-02, Word
   pair to regenerate with `scripts/facebook_notes.py`). Next meeting: regular, Tuesday, December 15,
   where the Athens bid package 4A ($36,724,827.60) is the one action item from 12-01.
2. **`propose_fixes.py` does not read attendance.** With 11-17 in the library, Potts's reference
   rose from 0.37 to 0.54 and the tool proposed ten 2026-09-01 lines to her, though that meeting's
   spec records her absent (not applied). Give specs a structured `absent: [...]` list (09-01:
   Potts; 11-17: Philippart; 12-01: Zendler, Melton; backfill from the notes) and have the tool refuse
   moves onto an absent trustee. Until then, read the spec's notes before accepting a move onto a trustee.
3. **Owner decisions waiting** (items under "Next"): one spelling per speaker, and the eight held
   renames to settle on video.
4. **12-01 confirmed the stored meeting list** (`meetings_cache`): `x-meetings-cache` read `hit`
   before the ingest, `miss` once after it, then `hit`, with 438 meetings and 12-01 at the top. Nothing
   left to check.

The 2026-11-26 start-here list is closed: 11-17's owner step is carried into item 1 above, and item 4
(the stored list's first real ingest) passed on 12-01.

The 2026-11-14 start-here list is closed: the three caption tracks it owed (02-03, 04-07, 08-18)
are current on YouTube (`caption_status.py`, 2026-11-26; drained 2026-11-15 08:20 UTC), and the
11-14 strategic planning retreat has no documents beyond the public-comment guidelines and no
recording (BoardDocs and TelVue, 2026-11-26).

**The archive's speaker attribution was corrected on 2026-11-13/14** by the voice library: 27 of the
32 meetings from 2025-01-21 to 2026-08-18, 177,171 words changed speaker (see the changelog and
/transcription). The 2026-11-14 QA pass found the one hand-settled meeting in the span (07-22) wrong,
a name the 11-13 republish had dropped (08-18), and 12 more lines the corrected library could place.
D1 and `transcripts/` match every spec line for line, and every caption track is current: the last
three (2026-02-03, 2026-04-07, 2026-08-18) drained at the 2026-11-15 quota reset and were confirmed
with `caption_status.py` on 2026-11-26.

**The 2026-11-10 workshop is ingested through chapters** (2026-11-13): 9 documents summarized
(the tenth, an Athens award recommendation, 400s on BoardDocs itself), the owner's Microsoft
Teams recording on YouTube as `gQwqU5icsIo`, a 3:14 transcript with every cluster resolved (0
audit flags), captions, 40 numbered chapters, description pushed, Facebook post and first comment
published in the group (`facebook/2026-11-10.md`). The identifier had put Matt Haupt's name on Emina
Alic's cluster; name plates in the room camera's close-ups settled it, and a second pass the owner
asked for split Melton out of Zendler's cluster and left 194 unsettled lines unidentified. The 2026-11-10 5 PM special meeting and the 2026-11-14 strategic
planning retreat have no attachments and no recording (checked 2026-11-26). TelVue has since
posted its own broadcast of the 11-10 workshop (`1068442`, 3:06:32); the archive keeps the Teams
version. See the changelog. On 2026-11-14 the
post's aide figure was corrected (158 to 104, not "almost 160" cut), every other figure was traced,
and the live post was diffed word for word against the source (FACEBOOK_NOTES rules 12-13).

**The 2026-10-20 regular meeting is ingested through chapters** (2026-10-23): 29 documents
summarized, the August check register handed across, TelVue `1054054` on YouTube as
`f5taR4cWg8g`, a 1:50 transcript with all 16 clusters resolved (0 audit flags), captions, 23
numbered chapters, description pushed, Facebook notes on the Desktop. The identifier had
the two achievement presenters swapped (I = Griffor, D = DiPilato), caught by content and a
cross-meeting voiceprint check, and the keyterm emit had been dropping the newest meeting's
terms at the cap (fixed). See the changelog.

**The 2026-10-06 workshop is ingested through chapters** (2026-10-10): 9 documents
summarized, on YouTube as `7JyXa8h7WrA` (TelVue `1050058`, workshops series `5075`), a
2:49 transcript with every cluster resolved (0 audit flags), captions, 25 numbered chapters,
description pushed. Alic and Haupt attended by Microsoft Teams. **Zendler and Melton shared
one diarization cluster all evening for the second time in five weeks** (after 2026-09-01);
it was split per utterance with seeded ECAPA embeddings — scripts and method in
`transcription/examples/2026-10-06/voice_split/`. The Baker oven packet extracted as control
characters and was OCR'd once the garbage detector learned that shape.

**Admin sign-in has no key since 2026-10-10**: type the admin phone number, pass Turnstile, enter
the texted code (60-second cooldown, 10 a day); verified live 2026-10-11. **Voice-split tool**:
`transcription/split_cluster.py` reproduces the 10-06 hand split (811 of 812 lines). **Facebook
notes** are generated by `scripts/facebook_notes.py` from `facebook/<date>.md`
([FACEBOOK_NOTES.md](FACEBOOK_NOTES.md)). Transcription stays on AssemblyAI `universal-3-5-pro`:
the pre-recorded API rejects `universal-3-6-pro` (3.6 is streaming-only), checked 2026-10-10.

**Sign-in and admin codes moved to Twilio Verify** (2026-10-10). Both are delivered by the
Verify service `VA86c587d1…`, from Twilio's pooled senders, so they no longer depend on the
campaign; the campaign keeps the owner-facing texts. Verified live with two admin codes, and
the old code was refused after the cancel. Inbound STOP now clears `sms_consent`. See
[ACCESS_CONTROL.md](ACCESS_CONTROL.md#codes-go-by-twilio-verify).

Everything SMS-related is built and verified. The YouTube channel is finished too, as of
2026-08-19: all 41 descriptions rebuilt from the corrected D1 anchors, the thumbnail backlog
cleared with `thumbnails.py --audit` reading 51/51 crest cards, and the agenda numbering fixed
and gated by a check that can now see the class of error that slipped past it.

**The 2026-09-22 regular meeting is ingested through chapters** (2026-09-25): 33
documents summarized, the July check register handed across, TelVue on YouTube as
`bao5FaflxhI`, a 1:38 transcript with all 26 clusters resolved (0 audit flags), captions,
24 numbered chapters, description pushed. The 2026-09-24 LWV candidate forum is transcribed,
delivered as a document (`transcription/forum_doc.py`), on the channel as `Nv1yNV4Mwos`
and on the site as a recording-only meeting (the meetings API unions `recordings`). The
2024 forum (`qQarjWMwXTI`, unlisted) is on the site as well, rebuilt from its .docx. See the changelog.

**The 2026-09-01 workshop is ingested through chapters** (2026-09-04): 10 documents
summarized, a 3:48 transcript with all ten speakers named from evidence, 22 numbered
chapters authored, on YouTube as `3pJjVfmMOT4` with captions and chapters, and live on
the meeting page. **Its speaker attribution was wrong and was corrected the same evening**:
the cluster labelled Melton was Alic (name plate on camera), Melton had been merged into
Zendler's cluster all night, and six trustees attended, not five. D1, captions, the
deliverables and the Facebook draft are re-pushed; the method is in TRANSCRIPTION.md and
`transcription/examples/2026-09-01/`. The YouTube token had to be re-minted first (its 7-day Testing-era
expiry was fixed at issuance); the consent is four clicks, documented in OPERATIONS.
The same session found two silent regressions: BoardDocs deep links had been missing
for every meeting since August (attachment path changed to `pfiles`), and the
2026-08-18 chapters carried no agenda numbers. Both are fixed.

**The 2026-08-18 meeting is fully ingested** — 14 documents, the June 2026 check
register handed to `tsd-checkregister`, and the TelVue recording on YouTube as
`ciIdYBDoQjw` with transcript, captions and 16 authored chapters. That is the whole
new-meeting pipeline exercised end to end; see `docs/OPERATIONS.md`.

**The corpus is fully scanned as of 2026-08-21** (3,382 documents as of 2026-10-23, all summarized). All 3,287 documents then had extracted
text, are in the FTS index, and carry three summary tiers — reconciled in both directions
against D1, zero drift. That is up from 2,798 the same morning: 489 documents had never
been parsed at all and were invisible to search. See
[parse-gaps/](parse-gaps/README.md).

**The re-summarization campaign finished 2026-08-21.** All five campaigns are complete —
fanout 26/26, remainder 76/76, wave2 121/121, orphans 4/4, packets 151/151 — across 720
document urls, median live `verbose` 10,489 characters. Closing it out turned up eight
documents that every campaign counter reported as done and that had never reached D1,
including the FY24 and FY25 budget books and the 0623 and 0624 ACFRs; those are stored and
verified now. See [RESUMMARIZE.md](RESUMMARIZE.md) for why the done-count could not see them.

Nothing is half-finished; the items below are new work, not loose ends.

- A2P campaign VERIFIED, SMS armed, delivery proven to a real handset.
- Sign-in codes by text; registration approval by replying `1`; question moderation by
  `YES <id>`; admin login by a code to the owner's phone (no key since 2026-10-10).
- Inbound is a router: `tsd-boarddocs` handles the owner's commands, `tsdfeedback-2026` receives
  survey replies by relay, and every message is logged to `/admin`.

---

## Now

### Decide whether the SMS layer is worth its cost
**Raised 2026-08-11 and not yet answered.** The honest question is whether phone verification
earns its keep, and it splits in two:

- **Owner-facing SMS is cheap and clearly worth it.** Approving a registration by replying `1`
  takes five seconds against unlocking a panel; the admin sign-in code is a real security gain. Costs
  pennies. Keep.
- **Respondent-facing phone verification is the doubtful half.** It is the largest friction
  increase available on a survey, it collects a phone number from every participant, it carries
  the shared-campaign risk, and `tsdfeedback-2026` had **zero responses** when it was built. That
  project's own notes say distribution, not code, is the open problem — and verification makes
  distribution harder, not easier.

`tsdfeedback-2026/docs/DECISIONS.md` already names the cost and records the reversal path: the
gate is one `readGrant()` check in `functions/api/submit.js`, making it advisory is a two-line
change, and the schema already tolerates a null `phone_hash`. **Reverse if the response rate says
so** — which means the decision needs response data, and there is none yet. Revisit once the
survey has actually been distributed.

### Stand up the Mac Mini runner
Nothing answers questions until this runs. `/ask` accepts and queues them, moderation texts work,
and the queue then sits there. Setup is five steps in
[../assistant/README.md](../assistant/README.md); a self-contained copy for emailing is on the
Desktop as `Ask-the-Archive-Mac-Mini-Setup.docx`.

The trap is the launchd `PATH`: `claude` installs to `~/.local/bin`, which a shell profile adds
interactively and launchd never does. Three `/Users/CHANGEME/` paths in the plist need replacing,
not two, and the failure is silent — the runner polls, claims a question, marks it `answering`,
then dies on `claude: command not found` and the question hangs 20 minutes.

### Turn on Twilio auto-recharge
Still not configured, and now closer to mattering. Console → **Billing → Billing Overview →
Enable auto recharge**; suggested `$10` trigger, recharge to `$25`. The balance went from $21.14
(2026-08-10) to **$13.16 (2026-10-10)** — about $4/month of fixed cost ($2 campaign + number)
with almost no texts — so it reaches zero around the turn of the year. Verify draws on the same
balance, so an empty account stops sign-in and admin codes as well as the alerts, and the A2P
registration can lapse for want of two dollars after the work it took to get approved.


## Next

### Give `facebook_notes.py` a figure check
The quote check sees only text in quotation marks, which is how the 11-10 post's wrong aide figure
(FACEBOOK_NOTES rule 12) went out. Add a `--figures` pass: list every number in the source, mark
each as found in the transcript, found in the meeting's own D1 chunks, or neither, and print the
"neither" lines for a person to trace to the deciding meeting's document. The 2026-11-14 QA did this
by hand (a throwaway script plus `wrangler d1 execute`); 16 of the post's figures were not in the
transcript as written; 15 traced to a file and the 16th was the transcript's "$200 grand". It is a prompt to look, not a gate: a number can be in the
transcript and still be misread, as "almost 160" was.

### Grow the voice library and re-run the checks each meeting
Settled references come from 07-22, 09-01, 09-22, 10-06 and 10-20; `discover()` picks up any new
`examples/<date>/speakers.json` with a voiceprint cache. **11-10 is skipped by a hard-coded
exception** ("the meeting being worked on") although its spec is final: drop the exception (and
give it a cache next to its workdir transcript), then re-run `backtest_voice.py` and
`propose_fixes.py` over the auto meetings, comparing with the published specs as TRANSCRIPTION.md
describes. Weak references: Potts (own lines 0.37, excluded) and Haupt (22 lines). After each new
settled meeting, also run `propose_fixes.py <settled dates>`: a hand check can be wrong (07-22).
Optional cross-checks the owner floated: a local Whisper transcript diffed against AssemblyAI, and
pyannote as a second diarizer (needs a Hugging Face token the owner would create). AssemblyAI stays
the source.

### Settle the eight held renames on video
`propose_fixes.py` holds these (TRANSCRIPTION.md, "The archive pass"); each needs a frame sheet or a
content check before it is named, under the confidence rule. 2025-02-25 E "Speaker E" → Matt Jansen
(11/12 lines at 0.83; held only because directors are not automatic targets); just under the bar:
2025-03-08 D → Vital Anne (0.50), 2025-04-01 C → Emina Alic (0.55), and five → Matt Haupt
(2025-09-02 H "David Dorton" 0.58, 2025-11-11 H 0.58, 2026-02-03 E 0.60, 2026-04-07 J "Tyler
Hansick" 0.64, 2026-04-28 B "David Recker" 0.61). Haupt's thin reference is the likely reason
five land on him; three of them carry a presenter's name the identifier read off the podium.

### Pick one spelling per speaker (owner decision)
D1 carries 234 distinct speaker strings, with variants of the same person: "Dr. Richard Machesky"
(7 meetings) vs "Richard Machesky" (37), "Vital Anne (President)" (2) vs "Vital Anne",
"Stephanie Zendler (virtual)", "Kris Griffor" (2) vs "Kristine Griffor" (9), "Dr. Recker" vs
"Dr. David Recker", "Trustee (unidentified)" (2) vs "Unidentified speaker", and bare
"Speaker A".."Speaker Z" left in 2024-25. The page filter matches substrings, so search still
finds them; it is a display inconsistency. Choosing canonical names is the owner's call; applying
them is a spec edit plus `publish_fix.py` per meeting (450 quota units per caption track).
`backtest_voice.ALIASES` already maps the variants for the voice tools.


### Tell approved applicants they are approved
Nothing notifies them. They register, wait, and have to guess when to come back — and approval
now takes five seconds by text, so the silence is more conspicuous than it was. Resend is live
and `sendEmail()` exists; this is a few lines in `/admin/decide` and in the registration branch
of `ownerCommandReply()`. Pre-existing gap, not a regression.

### Split the Twilio credentials so the auth token can rotate
Rotation has been open a while and is now harder: the token lives in **both** `tsd-secrets.env`
and `bot_config`, and they must change together. It cannot simply move to an `SK…` API key —
`twilioSigValid()` HMACs inbound webhooks with the **account auth token**, which is what Twilio
signs with, and `twilioSend()` reuses `twilio_sid` as both Basic-auth username and URL account.
Since 2026-10-10 `verifyPost()` (Twilio Verify, which delivers every code) authenticates the same
way — one more caller on the same token, and the one `/admin` sign-in depends on.
Doing it properly means separate config for send credentials and the webhook validation token;
Verify accepts an `SK…` key, so the send side can move to one.
(`tsdfeedback-2026` already sends with an API key, which is the safer pattern — it has no inbound
webhook to validate.)

### Make the plist PATH robust rather than documented
The 2026-08-10 fix swaps a silent failure for a documented one, but a half-edited plist still
leaves a literal `/Users/CHANGEME/.local/bin` — a nonexistent directory, harmlessly skipped, and
back to `command not found`. A launcher script that resolves `claude` at startup and fails loudly
would remove the class of error. Only worth it if it bites again.

### Move document metadata out of the FTS table
`chunks` is an FTS5 table, and its metadata columns (`id`, `url`, `file`, `meeting_date`,
`meeting_name`, `meeting_type`, `agenda_item`, `source`) are UNINDEXED: no index can be built on
them, so every lookup that is not a full-text MATCH reads all ~49,000 rows. Measured from
2026-11-04 to 11-29 (GraphQL `d1QueriesAdaptiveGroups`): opening a meeting (`/api/meeting`),
fetching a passage by id (`fetchCore`), the url lookups behind search results, and each
`DELETE FROM chunks WHERE id=?` from an ingest or `reconcile_chunks.py` read ~49k rows apiece
(the 53 deletes on 11-13 read 2.6M). The meeting list had the same cause at 1.15M a view and is
stored between writes since 2026-11-29 (`meetings_cache`, see the changelog): that removed most of
the reads, not the cause.
The fix is a regular metadata table keyed by the FTS rowid, indexed on `id`, `url` and
`(meeting_date, meeting_name)`, with the FTS table keeping only what it searches (`title`, `text`)
and readers joining on rowid. Every writer changes (the tsd-ingest Worker's `/d1insert` and
`/summaryput`, `upload_d1.py`, `summarize.py`, `scripts/ingest_meeting.sh`,
`scripts/reconcile_chunks.py`) and so does every reader in `worker.js`, so it wants a migration
that rebuilds both tables, an old-vs-new parity check of every endpoint, and `reconcile_chunks.py`
extended to the new table. `meetings_cache` can stay (a check costs ~100 rows).
Why it matters: with the meeting list stored, November's heaviest day would have been 2.7M rows
read (11-26, a QA pass). That is under the Free plan's 5M a day, but not by much, and nearly all
of it is these whole-table lookups and deletes. When this lands, re-measure and update
ARCHITECTURE, "Cost and limits".

---

## Later

### Re-push the older YouTube descriptions without the em dash
The description template opens with a colon since 2026-10-23 (the owner's no-dash rule;
the description is also the Facebook first comment). Only 2026-10-20 has been re-pushed;
the other 47 videos keep "Board of Education — …" until their next push. Queue them all
and drain with `anchors/push_pending.py`: 50 units each, about 2,400 of the 10,000 daily.
Waiting on the owner's go-ahead.

### Loose ends from 2026-09-04
- **`claude/blaine-amendment-tax-credits-wr2b0v`** on GitHub is a cloud session's
  prompt-history capture from 2026-08-08 (236 lines in `docs/PROMPT_HISTORY.md`, nothing
  else). Merge it into the history or delete the branch.
- **The prompt-capture hook only fires when Claude is launched inside the repo.** Sessions
  started from `~` (this one) leave no trace; their entries are reconstructed by hand.
  A user-level hook keyed on the working directory would close that.
- **Older transcripts may carry the same class of error** — a mapping settled on two
  matching lines with the rest of the persona unread. Two lines seen in passing on
  2026-09-04 contradict their speaker: 2026-02-03 0:53:56 "Emina Alic: … even back when my
  kids were in school" (her children are in school now), and 2025-12-09 0:21:13
  "Stephanie Zendler: when my daughter was taking Spanish, and this was 12, 15 years ago".
  Worth a pass with the persona check and a frame grab per cluster, meeting by meeting;
  nothing is known to be wrong beyond those two lines.

### Access-control and logging housekeeping
- **`/admin/users` is capped at `LIMIT 200`** and truncates silently, sorted pending-first. Fine
  at single digits; it will mislead long before it complains.
- **Deletes are permanent** — no soft-delete, no audit table, so a removed registration leaves no
  trace it ever existed. Denying preserves the row; deleting does not.
- **`sms_inbound` has no retention policy.** Volume is a handful of messages a month so it will
  not matter for years, but it grows without bound and stores senders' numbers in full.
- **Peer senders are stored in clear here.** `tsdfeedback-2026` hashes survey respondents'
  numbers in its own copy; because all inbound flows through this router, the same numbers land
  here unhashed. Hashing relayed senders would honour that project's choice — a small change to
  `logSmsInbound()`.

### Viewer and legacy code
- Convert the remaining source format the viewer links out (XLSX) if inline preview is ever
  wanted.
- Prune the legacy `--vectors` / `retrieve.py` code paths, superseded since v0.4.

### Secrets are macOS-only
`tsd-boarddocs-keysandsupportingfiles/tsd-secrets.env` lives on the Mac side, so the `status` and
`submit` subcommands of `scripts/a2p_resubmit.sh` cannot run from the Windows box.

---

## Deliberately not doing

- **A bypass header for `/admin/*`.** Only a session minted by redeeming a texted code opens it;
  an escape hatch would make the code decorative. Scripted reads go to D1 directly, and
  [ACCESS_CONTROL.md](ACCESS_CONTROL.md#break-glass) documents inserting an `admin_sessions` row
  when SMS is unavailable.
- **Sending with `MessagingServiceSid` instead of `From`.** Tested 2026-08-10: the number is
  campaign-associated, delivery is confirmed, and the existing 21610 handling works. First thing
  to try if delivery ever degrades, but not a change to make speculatively.
- **Bare `1`/`2` guessing which registration you mean** when several are pending. It lists them
  and asks instead. Approving the wrong person grants archive access to somebody never vetted.
- **Repointing the number's `sms_url` at another project.** A number has one webhook; doing this
  takes it rather than shares it, and fails silently. Peers receive by relay —
  [SMS_ROUTING.md](SMS_ROUTING.md).
- **A second A2P campaign for `tsdfeedback-2026`.** Verified against Twilio's docs: a Sole
  Proprietor entity is limited to one campaign and one number. Not available under this brand.

---

## If you are picking this up cold

Read in this order:

1. **[ACCESS_CONTROL.md](ACCESS_CONTROL.md)** — how anyone gets into `/ask` or `/admin`, and the
   traps (carrier-reserved keywords, the `/api/assistant` route prefix).
2. **[SMS_ROUTING.md](SMS_ROUTING.md)** — one number, several projects, and the relay contract.
3. **[TWILIO_A2P_10DLC.md](TWILIO_A2P_10DLC.md)** — carrier registration state and error codes.
4. **[OPERATIONS.md](OPERATIONS.md)** — ingest, summaries, deploy.

Two habits this project learned the hard way, both in `CHANGELOG.md` with the evidence:

- **Never trust one sample after a deploy.** Cloudflare serves old and new code interleaved for
  several minutes. It made an auth change look one-third open, and made a working log look like
  it was dropping writes. `deployments status` reporting 100% on one version does not mean
  propagation finished. Sample dozens of times, over minutes.
- **`201 queued` proves nothing.** Only a message resource's later `status` does.
