# Changelog

All notable changes to `tsd-boarddocs` and its tooling. Dates are UTC.
Versioning is loosely semantic; tags are pushed to GitHub (`git tag vX.Y.Z`).

## [Unreleased]

### Meeting 2026-12-01 (workshop) end to end — 2026-12-02

- 11 documents crawled (headless-browser fallback after a 403), extracted, in R2 and D1 (37 chunks, 6
  Office previews, 11 deep-link ids), summarized inline and checked before storing: every number in a
  summary traced to that document's own text, names checked the same way, read back from D1 equal.
  The Athens bid tabulation is byte-identical to the 11-10 and 11-17 copies; its summary was carried
  from 11-17, re-pointed to 3.B, with the residue note corrected (see the corrections entry). The
  stored meeting list behaved as designed: `hit` before the ingest, `miss` once, then `hit`.
- Keyterms from the packet; `eduCLIMBER` (lowercase first letter, so the shape test drops it) and
  `OLLA` added to the curated list.
- TelVue `1071158` (series 5075, 2:47:03; the room camera's Teams-style recording at Troy High) on
  YouTube as `Xb0DHvU3OzY`: typeset crest thumbnail, 2026 playlist, caption track (current), 35
  numbered chapters (numbering valid, every discussed item covered), description pushed.
- Transcript `6d288863…`, nine clusters. Spec in `transcription/examples/2026-12-01/` (`reattrib.py`,
  `build_spec.py`, `speakers.json`): D was Recker's presentation with seven of Haupt's lines (the
  identifier called all of D Haupt); seven lines under Alic's cluster are Potts (library alone
  0.64-0.83, close-ups); E is Alic ("like Mina is saying"); guests Nicole Gervais (Chartwells), Kyle
  Anderson, Dr. Jordan Dennis, Dr. David Recker, each limited to the window they presented in.
  Zendler and Melton absent (the chair); Philippart not heard, and the spec claims nothing about her.
  Audit 0 flags; 3.1% of words unidentified. D1: 983 lines, 12 speaker labels, 35 anchors.
- Facebook notes source `facebook/2026-12-01.md` (quotes pass the transcript check; every number
  traced to the transcript or the packet), Word pair on the Desktop.

### Corrections: the Athens bid-tab summaries and the 11-10 Facebook post — 2026-12-02

- **Two stored summaries miscounted the template residue.** The Athens BP#4A bid tabulation
  (byte-identical at 11-10 `1.b.`, 11-17 `8.C.` and 12-01) carries a Chippewa Valley "Site List" and
  seven Huron Valley Schools master-planning sheets (Oak Valley, White Lake, Lakeland, Milford,
  Administration, Grounds, Transportation); the 11-10 and 11-17 summaries said two sheets. All three
  tiers re-stored with the same wording as the 12-01 summary (only the residue sentences changed; read
  back from D1 equal). Backup of the old text in `scratch/backups/bidtabs-residue-2026-12-02/`.
- **The 11-10 post stated two plans as facts.** The JV baseball field bullet ended "It comes to the
  Board at the December 1 workshop", and the caveat sent "the rest of the Athens bids and the baseball
  field" there. Machesky had said "likely ... in December" (3:02:24), Trudel "hoping" by December 1
  (3:05:22); 12-01 had no baseball item and brought eleven Athens trades, with about $14 million more
  due in January (Trudel, 12-01 2:28:50). Now "Machesky said it would likely come to the Board in
  December, and Trudel hoped to have the final amount by the December 1 workshop", and "the next round
  of Athens bids to the December 1 workshop, and the baseball field likely in December". Edited in the
  live post from Chrome; the reloaded permalink equals the source word for word (1,737 words, same
  hash; 13 bold, 5 italic). The body's "Trudel said ... the rest come to the December 1 workshop"
  reports what he said and stands. FACEBOOK_NOTES rule 17, and a live-editing note under rule 11.
- **11-17 source caveat** (the post is not published: not in the group's published or scheduled
  content on 2026-12-02): "the other trades' contracts come to the board in December" is now "the other
  trades come to the board in rounds (eleven went to the December 1 workshop, and Trudel expects more
  in January)". Every other Athens figure and quote in both posts was re-checked against the
  transcripts and packets.

### Documentation pass — 2026-11-29

- **The free-tier claim made accurate.** README and ARCHITECTURE said everything runs on
  Cloudflare's free tier. They now say it is built to fit it, and ARCHITECTURE has a new "Cost and
  limits" table measured from 11-04 to 11-29: the account is on Workers Paid; D1 reads went over
  the Free 5M a day on four days, all from the meeting list, and with the list stored the heaviest
  day would have been 2.7M (92% of the rest is other whole-table reads of `chunks`); writes peaked at ~54k a day; the database is 394 MB (Free cap 500);
  p99 CPU was under 8 ms on every day but 11-18, and requests over 10 ms happened only on 11-15
  (12 ms) and 11-18 (16 ms); requests peaked at ~1,400 a day.
- **ARCHITECTURE:** the D1 row of the resources table lists every table group, not just `chunks` +
  `summaries`. The schema section says which columns are UNINDEXED and what a non-MATCH filter on
  them costs.
- **OPERATIONS:** a "Schema changes" section: how a `schema/` migration is applied (before the
  push), why `IF NOT EXISTS` is preferred (0015's `ADD COLUMN` cannot be re-run), and where the
  tables without a migration file come from. **TOOLING:** a `schema/` row.
- **ROADMAP:** reviewed 11-29. Start-here item 4: the 12-01 workshop is the first real ingest since
  the meeting list is stored, with the check to run. The metadata item's closing paragraph now gives
  the 2.7M figure and points to "Cost and limits".
- The 86% figure is dated 11-04 to 11-29 everywhere (it said "November" in two comments).

- **The cause:** `/api/meetings` (the 📅 Browse meetings timeline, also read by
  `download_troysd.py`) rebuilt itself on every view, at ~1.15M D1 rows read and 3-7 s of query
  time each. From 11-04 to 11-29 it ran 46 times and read 52.4M of the database's 60.9M rows (86%).
  `chunks` is FTS5, so its metadata columns cannot be indexed: the GROUP BY scanned the table once,
  then the recordings `NOT EXISTS` scanned it again for each of the 50 recordings. Equal daily
  totals (1,151,846 on 11-17, 11-21 and 11-23) were not a scheduled job, only unchanged data. The
  account went over the Free plan's 5M rows a day on 11-12, 11-13, 11-14 and 11-26.
- **The fix:** new table `meetings_cache` (`schema/0016_meetings_cache.sql`, applied before
  deploy) holds the built rows next to a signature: FTS5's structure record (`chunks_data` id 10)
  plus the `recordings` (date, name) list. A view reads the signature (~100 rows) and rebuilds only
  if it moved. No writer needs to clear anything: SQLite 3.54 rewrote the record on every write
  tested (insert, delete, UNINDEXED-only update, insert+delete in one transaction, batch,
  optimize), left it alone on reads and no-op updates, and never repeated a value over 2,000
  writes. The rebuild query now scans `chunks` once (a materialized CTE): 96k rows instead of 1.2M,
  with the same 437 rows in the same order on the live database. `boarddocs_url` is still mapped
  per request. New response header `x-meetings-cache: hit | miss | off`.
- **QA:** the old and new Workers ran side by side under `wrangler dev` on identical local
  databases through 16 states (before the migration; new meeting; rename; type change; docs
  deleted under a recording; recording added, re-pointed, removed; a summary row; optimize; a
  no-op update; a corrupt, non-list and emptied cache). The two lists were equal at every step,
  and the cache state was right at every step. A deliberately frozen signature was caught: the new
  meeting went missing.
- **Live** (`6539f58`, deployed 15:15 UTC): the first view was a `miss` (0.85 s), the next two
  `hit`s (~0.2 s). All three responses were byte-identical to the one saved just before the
  deploy (437 meetings). The Worker's signature query reads 103 rows in 1.1 ms.
- ROADMAP: "Move document metadata out of the FTS table", the root cause, which still costs ~49k
  rows for a meeting page, a passage fetch and each delete by id.

### Documentation and QA pass — 2026-11-26

- **Clean:** 3,411 documents = 3,411 summaries = 3,411 `sum:` rows; 45,796 chunks (+320 for
  11-17 on the 11-14 count), 0 duplicate ids, 0 documents without a summary or summaries without a
  document. The local index (11-10 and 11-17 only) equals D1 chunk for chunk, 450 of 450. 50
  recordings / 23,597 utterances / 728 chapters, every recording with both, 0 orphan dates.
  `qa_numbers.py` unchanged (16 COVERED / 11 ORDER over 48 meetings; nothing from 11-17). 10 of 10
  Office previews since 11-10; 20 of 20 11-17 files carry a BoardDocs deep link.
- **11-17 re-verified end to end:** D1's 141 lines equal the spec rebuilt through the shared namer;
  `transcripts/` byte for byte; the live caption track, downloaded, equals the local SRT cue for cue
  (141, identical text and speaker tags, 27 cues with the corrected names); the live description
  equals the Facebook first comment line for line; `/api/meetings` and `/api/recording` serve the
  meeting (20 documents, 16 chapters, 141 lines); the 20 stored summaries equal the validated files.
  The September register is live on tsd-checkregister, whose README had stopped at the July build
  (229,154 lines); now 230,836 / 159 registers / 52 tracked PDFs (422c6a6).
- **The library re-check found a false proposal.** `propose_fixes.py` over 11-17, 10-20, 10-06,
  09-22 and 09-01: nothing for the first four, but ten 09-01 lines (317 words, mostly Zendler's)
  proposed for Potts, who was absent that night by the spec. The cause is today's meeting: its five
  strong Potts lines lifted her reference from 0.37 to 0.54 (re-running without 11-17 gives only
  the older 7-line Janicki/Zendler proposal). Not applied; ROADMAP item for an `absent` list the
  tool honours.
- **The extractor change holds:** renamed copies of a real .docx, .pdf and .xlsx (each under the
  other two's extensions) extract exactly like the originals, and the originals are unchanged.
- **Two tool gaps from 11-17 closed.** `keyterms_index.py --meeting` exits 3 when the meeting has no
  stored summaries (its packet source), and `run_meeting.sh` stops on it
  (`ALLOW_NO_PACKET_KEYTERMS=1` for a meeting with no documents); checked on 11-14 (3) and 11-17
  (0). `summarize.py --prep-batches` hands agents the extracted `_text` file instead of the joined
  chunks, which repeated ~100 tokens at every boundary: the September register is 1,317 lines, as
  in the file (1,506 joined). OPERATIONS no longer blames those repeats on page overlap, and the
  workflow prompt no longer says the text may be cut at 6,000 characters.
- **Docs:** TRANSCRIPTION (keyterms need stored summaries; 11-17's lessons: a guest gets the nearest
  library voice, one cluster held three people, a cabinet member off the roster still speaks, an
  absence from the chair; a new settled meeting changes the library; season coverage to 11-26; the
  checklist), OPERATIONS (summary reuse for byte-identical files, the extension that lied, the
  chain's order), FACEBOOK_NOTES rules 15-16 ("most of the meeting" is a measurement; no quoting an
  unidentified line), TOOLING (the 11-17 example and three behaviour changes), ROADMAP (start-here
  rewritten; the 11-14 list closed: the three caption tracks are current, confirmed on YouTube; the
  retreat has no documents or recording), PROMPT_HISTORY (this session).

### Meeting 2026-11-17 (regular) end to end — 2026-11-26

- 20 of 21 documents crawled, extracted, in R2 and D1 (9 Office previews), all summarized: five
  carried over from byte-identical 11-10 files (audit report and slides, Athens bid tabs, both Ford
  quotes) with their meeting references re-pointed to 8.A/8.C/8.D, the rest by three agents (check
  register, P-card, 13 short documents) and checked before storing: every figure traced, the P-card
  lines sum to the printed $347,836.08 and the register's 11 fund totals to $5,145,006.40. The
  Athens award recommendation 400s on BoardDocs, as on 11-10. The September 2026 register went to
  tsd-checkregister (939 rows; 5752159, live).
- **The P-card report is an Excel workbook named `.pdf`**; it extracted empty and never reached D1.
  `extract_all.py` now trusts magic bytes over an unambiguous extension (c855735). D1 holds a P-card
  report for every month since May 2024, so this was the first.
- TelVue `1069128` (series 4132, 0:59:12) on YouTube as `2H3Dt7bWgSU`: crest-card thumbnail, 2026
  playlist, caption track, 16 numbered chapters (QA clean), description pushed.
- Transcript `bb23616d…` (the second run: the first, `44c31989…`, ran before the summaries were
  stored, so `keyterms_index.py` found no packet terms and "Girl Botz" came out as "Girl Bots" and
  "Girl Scouts" 18 times). Spec in `transcription/examples/2026-11-17/` (9b57b02): cluster H is the
  Plante Moran presenter at the podium, not Haupt; C held the Girl Botz coach, Potts and two of
  DiPilato's lines; DiPilato named from the library (0.63-0.64) and Trudel's hand-off ("We'll let
  Christine figure that out"); Philippart absent (the chair), every vote 6-0; audit 0 flags, 1.9%
  unidentified.
- Facebook notes source `facebook/2026-11-17.md` (quotes checked by the script; every number traced
  to the transcript or the packet), Word files on the Desktop.

### 11-10 Facebook post: the aide figure corrected, and a figure QA — 2026-11-14

- **The post overstated the aide cut about threefold.** "(almost 160 aide positions were part of
  the $12 million in cuts)" came from Trudel's "almost 160 across this district" (0:17:05), which
  was the headcount before the cuts. The June 1 reduction list (`Board_Budget_Reduction_Communication
  6-1-26.pdf`; also the 07-22 special education narrative) has "Student Support Aide – Gen Ed (from
  158 to 104 FTE)", $1,334,362. Now "(the $12 million in cuts took student support aides from 158
  to 104)" in `facebook/2026-11-10.md` and in the live post, edited from Chrome (that phrase the only
  change in the editor; persisted after a reload, bold intact).
- **Every other figure in the post re-checked:** each number either appears in the transcript or in
  the meeting's own files (audit 1.a, steel 1.b, leases 1.c, the special education slides), and the
  claims about earlier states were traced: Level 2 none → 5 and Level 3 three → 8 (slide read with
  `pdftotext -layout`; the database copy has the columns scrambled), 100 schools of choice students
  with IEPs and 26 in categorical programs (the slide; the transcript's "126" is a speech-to-text
  slip), Tier 3 cases 11 → 35, 70 move-ins last year, the 9:12 p.m. end (the Teams file starts at
  17:58:02, plus 3:13:53).
- **Live post = source, word for word,** except the lede, which the owner had posted as "three hour
  and fourteen minute"; the source now matches (1,694 words both). `facebook_notes.py` passes.
- **The restored-support bullet now names its speakers.** It had no speaker, under a section that
  opens "Dan Trudel presented", and it merged two men's statements. Now: Machesky gave the over-$1
  million figure, the secretaries and TCs, and his own note that the reported figure is "just under
  a million" until more aides are hired (0:14:45; voice 0.90 vs Trudel 0.46, on camera at 0:15:05);
  Trudel gave the eight aides and the January amendment (0:17:05, 0:18:45; 0.94 and 0.90). Source
  and live post (1,721 words both).
- **The schools of choice $1 million is Trudel's** (2:49:08 and 2:49:35): voice 0.82/0.81 vs
  Machesky 0.51/0.50, he opens "And Rich, just for the record too", and the camera at 2:49:20 and
  2:49:45 shows Machesky listening. The post's "Trudel said" stands.
- FACEBOOK_NOTES rules 12 (a figure about a past decision comes from that decision's document),
  13 (the source stays equal to the live post) and 14 (a claim names its speaker when a reader
  could guess wrong); rule 1 now says the quote check sees only quotes.
- A reply to a group member's question about the schools of choice $1 million (enrollment
  stabilization now counts three years of enrollment, about $1 million unbudgeted; 2:49:08) was
  drafted; the owner posted it. At his request its last clause ("so pausing new schools of choice
  seats for 2027-28 shouldn't cost the District that revenue", more than Trudel said) was replaced
  from Chrome with Trudel's words: "I think we're comfortable knowing that they're going to
  compensate us," meaning the state. The link (t=10148) kept.

### Handoff for the next session — 2026-11-14

- `transcription/caption_status.py`: read-only check of each caption track's `lastUpdated` against
  its local SRT (STALE / current / NO TRACK); tested against a stubbed API, since the day's quota
  was spent (a live call 403s, as its docstring says).
- ROADMAP opens with "Next session: start here": the three owed caption tracks (02-03, 04-07,
  08-18) with the exact commands, the 11-14 retreat to ingest, and the two owner decisions.
- Re-checked before writing it: D1 still equals every corrected spec line for line (29 meetings,
  16,975 lines); 3,391 summaries, 48,867 chunks, 49 recordings / 23,456 utterances / 712 chapters;
  git clean and pushed.

### Documentation and QA pass — 2026-11-14

- **Clean:** 3,391 documents = 3,391 summaries = 3,391 `sum:` rows; 48,867 chunks, 0 duplicate
  ids, 0 documents without a summary or summaries without a document (two short summaries are of
  one-paragraph source files). 11-10's 130 chunks equal the local index chunk for chunk (the local
  index holds only 11-10, so `reconcile_chunks.py` was scoped to it). 49 recordings / 23,456
  utterances / 712 chapters, every recording with both, 0 orphans. `qa_numbers.py` unchanged
  (16 COVERED / 11 ORDER over 47 meetings). The audit's 5 flags are raw workdir files (a backup,
  the two forums, 07-22 and 09-24 before naming); all three meetings are named in D1.
- **Speaker attribution re-verified end to end:** every corrected meeting rebuilt through the shared
  namer equals D1 line for line (29 meetings, 16,975 lines) and `transcripts/` byte for byte; one
  caption track downloaded and compared cue for cue (2025-12-09: 821 cues, identical speaker tags,
  the corrected names live).
- **2026-07-22 was wrong, and it was the hand-settled one.** Cluster G's 1,793-word facilities
  update is Christine DiPilato, not Rob Carson: the superintendent hands over with "I did want to
  ask Mrs. DiPilato" (1:12:06), G's lines score 0.68-0.92 against her voice (next 0.44), and the
  camera shows a woman presenting from 1:12 to 1:23. The identifier had said DiPilato; the July
  check overruled it on topic. G's early interjections, "Sure, I can." and one 96-word
  administrator's line filed under trustee Potts (Griffor 0.70 vs Melton 0.67) are now
  unidentified. D1, `transcripts/`, the example copies and the caption track re-pushed.
- **2026-08-18 had regressed in the 11-13 republish:** the public commenter "Beau Taylor" (720
  words; the chair: "Thank you, Mr. Taylor") had been written into the workdir JSON's speaker
  field, not the spec, and offline re-attribution re-fetches the raw transcript, so he became
  "Speaker E". Restored through the spec. Found by diffing each `scratch/backups/<date>/` file
  against the published one: every other meeting matched the proposal to the word.
  `publish_fix.py` now stops when the workdir JSON carries a name the spec does not.
- **12 more lines placed** in six meetings (2025-09-02, 2025-10-07, 2025-12-09, 2026-02-03,
  2026-04-07, 2026-08-18): with one stray line out of Potts's 07-22 lines, her unusable reference
  stopped shadowing Melton's voice, and the 0.60 / 0.15 rule now moves nine lines to Melton
  (0.75-0.94) and one each to Zendler, Haupt and Griffor, each read in context. Added as `reassign`
  rows (not `--write`, which would have dropped the hand corrections). D1 and `transcripts/` are
  current; **three caption tracks (02-03, 04-07, 08-18; one line each) are queued** for the 11-15
  quota reset: the 03:15 drain had spent most of 11-14's quota, which this pass first misjudged.
- `propose_fixes.py`: HELD lines name the bar actually missed ("not an automatic target" printed
  as "median 0.83 < 0.56" before).
- **/transcription:** "591,604 words in those meetings" sat under "the 32 meetings" but was the 26
  corrected ones; now 673,688 for all 32, with 142,894 renamed and 34,277 unidentified across 27
  corrected meetings (recomputed from the backups; the 11-13 tally had missed the 08-18 loss).
  "Three consecutive meetings" is "three workshops in a row" (10-20 sat between); Potts's reference
  0.37 (was 0.30, before the 07-22 fix); the captions sentence and a paragraph on 07-22 ("a hand
  check is one more signal, not the last word"). Share card and tags 177,000. The back-test figures
  were reproduced exactly from the blind run (`7bf3868`, pre-fix 09-01 key: 2,449 lines; 64.0% /
  99.3% / 1.4% at 0.60, margin 0.10); today's script on the corrected key gives 61.9% / 100% / 1.6%.
- **Text sizes:** /transcription's tag and stat captions, /singularity's stat captions and the home
  page's "coming soon", type labels, badges, counts, pills, chips and the MCP address were 10.2-12.5
  px; all now 12.8 px (the owner's 12.5 px floor). 360 and 402 px renders: no horizontal overflow
  on `/`, `/transcription`, `/singularity`.
- **Docs:** TRANSCRIPTION (the 07-22 story corrected, "The archive pass" and its QA lessons, content
  ownership as a prior not proof, reproducing the back-test, season coverage to 11-14), TOOLING (six
  voice-library tools, the 11-10 example, the page and its card), ROADMAP (status; held renames and
  speaker spellings as items). Closed: **the Zendler/Melton back-check**, superseded by the archive
  pass, which scored every 2025-26 line against both voices; its two known contradictions
  (2026-02-03 0:53:56, 2025-12-09 0:21:13) now read Philippart (0.72) and Anne (0.81).

### /transcription share card — 2026-11-13

- Link previews for /transcription: `public/transcription-card.html` (1200×630, the page's voice-cloud
  background with the three headline numbers) rendered to `public/transcription-og.png` by
  `scripts/build_transcription_card.py`, which stamps the PNG's sha256[:10] into the og:image and
  twitter:image `?v=` so Facebook re-fetches it when the card changes. Re-run it after editing the card.

### Archive corrected by the voice library — 2026-11-13

- 32 meetings (2025-01-21 to 2026-08-18) voiceprinted from the channel's audio and checked cluster by
  cluster against the hand-settled library (`cluster_check.py`, `propose_fixes.py`). The 2025 backfill's
  automatic namer had often put a wrong name on a whole cluster: president and vice president swapped
  (2025-01-21), the Athletics Director's presentation under a trustee who shares his first name
  (2025-12-09, ~8,000 words), recognitions presenters and outside trainers labeled as trustees.
- Rules: rename only on a 60% majority with a median above a per-person, per-meeting bar; trustee labels
  the voice contradicts become `Unidentified speaker`; line moves cannot undo a held rename; automatic
  targets are the board and cabinet regulars only; Potts's reference is unusable (own lines 0.30) and
  excluded. Ten renames held; on video/content three were rightly held (presenters, not Haupt), three were
  real errors confirmed by hand (`voice_confirmations.json`), one inconclusive.
- Published with owner approval: 26 meetings, ~174k of 592k words changed speaker (140k renamed, 34k
  unidentified); every audit clean; D1 and transcripts/ updated, chapters untouched, prior outputs in
  scratch/backups/. Caption tracks: 15 pushed 11-13, the last 11 at the 2026-11-14 03:15 ET quota reset
  (`scratch/caption-drain/`); all 26 confirmed on YouTube by each track's lastUpdated.
- `/transcription` ("Who Said That?"): the method, the back-test and this review, linked from /singularity.

### Voice-library back-test — 2026-11-13

- `transcription/backtest_voice.py`: leave-one-out over the four settled 2026 meetings (2,449
  lines). With 2 seed turns per person, a 0.60 score names 64% of lines at 99.3% precision and
  names 1.4% of guest lines as a library person; that is now the bar for moving a line on voice
  alone. Three 11-10 moves at 0.51-0.57 reverted to unidentified (Melton 12 lines; unidentified
  2.4%); D1, transcripts/ and captions re-pushed.
- Reviewing its five confident disagreements against video found **two real errors in the
  published 09-01 transcript**: 2:28:14 is Kristine Griffor, not Melton (camera on the presenters'
  table, "our principals", voice 0.81); 3:45:18 is Audra Melton, not Alic (Alic listening at her
  plate). 1:40:08 and 2:19:08 are now unidentified; the 10-06 flag was a false alarm (both remote
  trustees muted on their Teams tiles). 09-01 re-attributed offline (exactly 4 lines changed),
  re-pushed to D1, transcripts/ and its caption track.
- Voiceprint caches built for 09-01 and 09-22.

### Meeting 2026-11-10 (workshop) end to end — 2026-11-13

- 9 documents crawled, extracted, in R2 and D1 (130 chunks, 1 Office preview, 10 deep-link
  ids), summarized inline and checked before storing (every figure traced to its source; the one
  computed sum labelled). The tenth attachment, `1.b. BP#4A Athens High School - Award Rec
  11.5.26 (8%).docx`, returns HTTP 400 from BoardDocs itself for every encoding of its name (the
  `%` in it); nothing to fetch. The file prefixes (1.a-1.d) are not the agenda numbers; summaries
  cite the published outline (3.A-3.D, 2.A, 2.D).
- **`extract_all.py`: trailing empty spreadsheet cells are dropped.** The Athens bid tabulation's
  sheets run to column XFD, so each row carried 16,000+ tabs: 3.2 MB of text holding 17 KB of
  content, which would have been 303 chunks instead of 17. Older .xlsx documents already in D1
  were extracted the old way.
- The recording is the **Microsoft Teams recording of the board-room camera** (owner supplied;
  TelVue still had nothing after 2026-10-20). It speaker-tracks: a close-up of whoever is talking
  over a wide strip of the room, and the name plates are legible in the close-ups. On YouTube as
  `gQwqU5icsIo` (typeset card, 2026 playlist, caption track, 40 numbered chapters, description
  pushed).
- Transcript `94f26be6…`, 12 clusters. **The identifier named Emina Alic's cluster Matt Haupt**:
  every close-up during cluster I's turns shows the woman at the EMINA ALIC plate speaking while
  Haupt listens beside her, and the cluster says "Matt just says". `split_cluster.py` seeded from
  those turns put 53 of 63 lines on Alic. Voiceprints against each settled cluster, read with context, then moved 16
  lines to their speaker (Zendler's two study questions sat in guest clusters; four of Alic's lines
  sat under Anne); guest clusters close with time splits, and 57 interjections (130 words) stay
  unidentified. Audit: 0 flags, 0.0% unattributed. Spec in
  `transcription/examples/2026-11-10/speakers.json`.
- Facebook notes source `facebook/2026-11-10.md` (no dashes; quotes checked by the script).
- **Second attribution pass (same day, after the owner reported errors).** Cluster G was Zendler and
  Audra Melton merged; Melton was present (black hoodie beside Haupt) and her lines (MASB report,
  growth percentiles, "Christine, just to clarify" and 11 more) were filed under Zendler. A voice
  library from the 10-06/10-20 specs plus camera-confirmed turns re-scored every line: 17 moved, and
  under the owner's confidence rule 191 lines (756 words, 2.3%) are now `Unidentified speaker`,
  including the one line once given to Haupt. D1, `transcripts/` and the caption track re-pushed;
  the live Facebook post corrected (Melton's MASB line; one unsettled quote removed).

### Documentation pass — 2026-10-23

- Counts, checked against D1: 3,382 documents = 3,382 summaries = 3,382 `sum:` rows, 0
  documents without a summary; D1 = index at 45,346 chunks (`reconcile_chunks.py`, 0
  missing / stale / duplicate); 48 recordings (46 board meetings + 2 forums) / 22,581
  utterances / 672 anchors, 0 orphan utterances; `qa_numbers.py` unchanged at 16 COVERED /
  11 ORDER over 46 board meetings.
- TRANSCRIPTION: the keyterm cap policy and the 10-20 tie-break bug; "Two presenters whose
  names sound alike" (the cross-meeting voiceprint check) and "Guest clusters keep
  collecting after the guest leaves"; how the chair's unnamed "6 of our 7" plus six
  in-room trustees settles an absence; the checklist points to both; season coverage
  through 2026-10-20, and the 2025-02-11 workshop recorded as live (the section had said
  it stayed off the site since v0.17.0 rejoined it); anchor counts.
- OPERATIONS: why a regular meeting's summaries went to parallel agents, and the two
  checks before storing (figures trace to the source; computed aggregates reconcile to a
  printed total). FACEBOOK_NOTES: rules 7-9 (no dashes, the owner's own comment in the
  first person, name what a slide's number counts) and the colon title format. TOOLING:
  the emit's cap policy; 46 authored anchor sets, one per board meeting. ROADMAP: document
  count; re-pushing the 47 older descriptions without the em dash, awaiting the owner.
- `transcription/examples/2026-10-20/voice_check/`: the two voiceprint scripts as run,
  with paths made repo-relative and a README.
- PROMPT_HISTORY: this session added by hand; three image-proxy subprocess prompts logged
  on 2026-09-25 (before the hook learned to skip them) removed from between that
  session's items 2 and 3.

### Meeting 2026-10-20 (regular) end to end — 2026-10-23

- 29 documents crawled, extracted, in R2 and D1 (14 Office previews, 29 deep-link ids),
  summarized by four agents and checked before storing: every url present, every figure
  traced to its source or labelled as computed (the P-card and check-register aggregates
  reconcile exactly to their printed totals, $334,099.07 and $10,530,877.28). The August 2026
  check register went across to tsd-checkregister (743 rows = printed TOTAL REPORT).
  `reconcile_chunks.py`: D1 = index at 45,346 chunks.
- TelVue `1054054` (series 4132, 1:50:01) on YouTube as `f5taR4cWg8g`: crest-card
  thumbnail, 2026 playlist, caption track, 23 numbered chapters (gates clean), description
  pushed.
- Transcript `c1f10cb6…`, 16 clusters, all resolved (spec in
  `transcription/examples/2026-10-20/speakers.json`; audit 0 flags, 0.0% unattributed).
  **The identifier swapped the two presenters**: it named the elementary presenter DiPilato.
  Content (elementary vs secondary) and a cross-meeting voiceprint check against 2026-10-06
  (I↔Griffor 0.82, D↔DiPilato 0.63, each ~0 for the other; controls 0.69–0.79) settled it;
  "Christine" and "Kristine" sound alike, so the chair's hand-offs could not. The TCCHS rep's
  lines were spread over three clusters (D, K, M) and come back to one speaker by name plate
  and voice. Philippart absent (the chair's 6 of 7, and the six others all spoke).
- **Keyterm cap: the tie-break kept the oldest terms.** The first time the merged list hit
  1,000 (923 indexed + 314 curated), the emit dropped 180 terms — all of them from this
  meeting's packet, including student names read aloud in the National Merit resolution —
  because the "then most recent" sort key sorted date strings ascending. Fixed with stable
  passes; the drop now falls on one-off terms from 2026-08-18 and 09-01, which stay indexed.
- Facebook notes source `facebook/2026-10-20.md` (7 quotes checked against the transcript),
  written without em or en dashes per the owner's preference. The description template
  (`push_desc.py`) now opens "Board of Education: Regular Meeting, …" instead of an em dash,
  so the first comment carries none either; 10-20 re-pushed, other videos keep the old line
  until their next push.

### Closing QA pass — 2026-10-10

- Clean: D1 = index at 45,139 chunks (`reconcile_chunks.py`), 3,353 documents = summaries =
  `sum:` rows, 47 recordings / 22,276 utterances / 649 anchors, 0 orphan utterances; 10-06
  audit 0 flags; `qa_numbers.py` unchanged (16 COVERED / 11 ORDER over 45 meetings); `/`,
  `/admin`, `/ask` 200; `/admin/login/start` refuses without Turnstile; no `admin_key` row.
- AssemblyAI: the pre-recorded API rejects `universal-3-6-pro` (accepts `universal-3-pro`,
  `universal-2`, `universal-3-5-pro`); the pipeline stays on 3.5 Pro. 3.6 is streaming-only.
- Docs: the split tool added to the new-meeting checklists (TRANSCRIPTION, OPERATIONS); the
  roadmap's status brought current; SMS_ROUTING no longer mentions the admin key; prompt
  history completed by hand (this session started from `~`).
- Twilio balance still $13.16; auto-recharge still off (ROADMAP).

### `transcription/split_cluster.py` — the voice split as a tool — 2026-10-10

- Splits a diarization cluster holding two or more people from ECAPA voiceprints seeded at
  evidence-backed times: per-line assignment with margins, mid-turn hand-offs cut at the
  longest pause, staff lines returned, and the person's lines found under other clusters.
  Report-only by default; `--write` merges tagged rows into the spec, hand-made rows winning.
  Persistent venv `scratch/venv-voice`; voiceprints cached per transcript.
- **Tested against the hand-made 2026-10-06 spec** from the raw transcript: identical hand-offs
  (same words), staff lines and other-cluster lines; re-attributed through `--write`, 811 of
  812 lines identical to what was published.
- The test found two bugs before anything was written, both in seed resolution, and the
  tool's seed-separation check flagged the first on its own (same-person cosine 0.32). A seed
  time now means the line labelled with that second, then the line containing it. Lines
  whose start time is shared with another utterance are never moved.
- ROADMAP: the tool item is done; the back-check of meetings where both trustees attended is
  the next item.

### Admin sign-in without the key — 2026-10-10

- **`/admin` no longer has an admin key** (owner's request). Sign-in is a code texted to the
  owner's phone, sent only when the admin phone number is typed in (any format; compared
  after `normPhone()`), the Turnstile check passes (required for this endpoint, 503 without
  it), no code went out in the last minute, and fewer than 10 went out today
  (`ADMIN_CODES_PER_DAY`, migration `0015_admin_otp_daily_cap.sql`, applied before deploy).
  A wrong number gets the same neutral reply and sends nothing. One factor now —
  possession of the phone — where there were two; ACCESS_CONTROL §5 sets out the trade.
- The owner's number is out of the docs (it is the typed gate now); the webhook test recipe
  takes it as `$OWNER`. `admin_key` / `ASSISTANT_ADMIN_KEY` retired.
- **Verified live 2026-10-11 00:30 UTC:** the owner signed in with the number + Turnstile +
  code; Verify's attempt moved to `converted` / `CONFIRMED` (the `approved` settle, by phone
  number, works), nothing fell back to the Messages API, `admin_otp` counted 1 for the day.

### Facebook notes: format recorded, generator added — 2026-10-10

- **`docs/FACEBOOK_NOTES.md`** records the post-meeting Facebook format as read from the
  posted 2026-09-01 and 09-22 notes (title line, recording line, bold lede, bold headings,
  `·` bullets, italic stand-alone quotes, "Also at this meeting", bold "One important
  caveat" over an italic paragraph) and the first comment (the YouTube description,
  verbatim), with the content rules that came from caught errors.
- **`scripts/facebook_notes.py`** builds both as paste-ready Word files from
  `facebook/<date>.md` and D1, and refuses a post whose quotes are not word for word in the
  attributed transcript; mutation-tested (a changed quote and a dropped caveat both fail).
  `facebook/2026-10-06.md` is the first source kept in the repo; 16 quotes checked.

### Documentation and QA pass — 2026-10-10

- **D1 was not the index, chunk by chunk, and the document-level checks could not see it.**
  Twelve documents re-extracted with more text in the 2026-08-21 parse-gap recovery still
  had only their first chunk in D1 — 38 chunks missing, 19 of them from one 20-chunk
  article — because `upload_d1.py --new-only` skips any url already present. And the PEPS
  report (March 2025) carried its 46 glyph-garbage chunks beside its 26 OCR'd ones,
  because nothing removes an old extraction's rows. New `scripts/reconcile_chunks.py`
  diffs D1 against the index by chunk id; `--fix` inserted the 38 and deleted the 46.
  D1 now equals the index at 45,139 chunks, 0 duplicate ids.
- **The PEPS report is summarized from its text for the first time.** Its 3,444-character
  summary had been written from glyph ids ("the honest result of summarizing nothing",
  RESUMMARIZE.md); the OCR'd study now gives Plante Moran's projections (Method 1 K-12 FTE
  11,598 in 2024 to 10,617 in 2029). The grade-band figures were checked by summing to the
  K-12 totals, which caught one misread row before it was stored.
- **A second shape of glyph garbage.** The 2026-10-06 Baker oven packet decoded to raw
  control characters (70% of the text, 0.4% words), which `_is_glyph_garbage()` did not
  recognise; it now does, and across the corpus it flags exactly that one file. Re-extracted
  by OCR (38,858 characters) and its D1 rows replaced.
- **Runbook fixes found by running it:** TelVue workshops are series `5075`, not `4132`
  (regular meetings only); the yt-dlp format id is bitrate-derived and changed (2389), so
  the runbook selects by height; a sentence in TRANSCRIPTION's TelVue note had lost its
  subject (fetch the player root). `extract_all.py` takes no arguments, so `--help` runs a
  full pass (harmless — it skips existing outputs); TOOLING says so.
- **`upload_transcript.py` no longer deletes chapters it was not given.** It wiped a meeting's
  `transcript_anchors` on every push and re-inserted only `--anchors`, so re-pushing utterances
  after a spec fix silently removed the authored chapters unless they were passed back in (in
  the workdir format, which the authored files are not). Chapters are now replaced only when
  `--anchors` is given; verified on 2026-10-06 (25 chapters kept).
- 2026-10-06 attribution, second look while drafting the Facebook notes: three replies to the
  chair's roll of the remote trustees were filed under staff (two Alic, one Haupt), and the
  service had emitted two of Anne's sentences a second time as zero-length staff utterances.
  All pinned in the spec; D1 and captions re-pushed, 0 audit flags.
- Counts: 3,353 documents = summaries = `sum:` rows; 47 recordings, 22,276 utterances,
  649 anchors, 0 orphan utterances; `qa_numbers.py` unchanged at 16 COVERED / 11 ORDER over
  45 board meetings; every thumbnail a crest card (the new one at 0.978).

### Meeting 2026-10-06 (workshop) end to end — 2026-10-10

- 9 documents crawled, extracted, in R2 and D1, summarized (no check register in the
  packet). TelVue `1050058` (workshops series `5075`) on YouTube as `7JyXa8h7WrA`, typeset
  crest card, 2026 playlist, caption track, 25 numbered chapters, description pushed.
- Transcript `df86af51…`, 8 clusters, every one resolved with evidence (spec in
  `transcription/examples/2026-10-06/speakers.json`, 0 audit flags). Alic and Haupt
  attended by Microsoft Teams; Paul Crane, the new director of safety and security,
  introduced himself. **Cluster B held Zendler and Melton all evening** — the second
  time after 2026-09-01 — and was split per utterance by seeded ECAPA embeddings, with two
  mid-turn hand-offs cut at the word boundary and two of its lines returned to staff.
  The identifier's own mapping had split DiPilato and Haupt across two clusters each.

### Sign-in and admin codes by Twilio Verify — 2026-10-10

- **Codes are delivered by Twilio Verify** (service `VA86c587d1…`, "Troy SD Archive", on the
  same akarpo@gmail.com account), from Twilio's pooled senders, which are exempt from A2P
  10DLC. Resident sign-in and admin 2FA no longer depend on the Sole Proprietor campaign,
  which keeps the owner-facing texts and the inbound router. (`foxhalltroy` is moving to
  Verify too, on its own account, because its campaign keeps being rejected. This
  campaign is VERIFIED; the point here is that sign-in no longer depends on it.)
- **Verify only delivers** (`CustomCodeEnabled`). Generation, hashing, expiry and attempt
  counting stay in D1, so SMS and the email fallback keep one checking path. `sendCode()`
  cancels the number's pending verification before each send and falls back to the
  Messages API if Verify refuses; a correct entry marks the verification `approved` via
  `waitUntil` (the Worker's `ctx` is now passed to `handleAssistant`). Both updates address
  the verification by phone number, so no schema change. Armed by one `bot_config` row,
  `twilio_verify_sid`; deleting it restores the old path.
- **Inbound STOP now clears `sms_consent`** (was a ROADMAP item). A STOP to the archive's
  number no longer blocks codes at the carrier, because they come from other numbers, so the
  webhook records the opt-out itself before routing. `START` is not read as consent.
- **Verified live:** the first admin code (`VE9b16…`) was delivered by Verify to Verizon with
  nothing in the Messages log; a second request inside the window turned it `canceled` and
  created `VE5f84…`; the superseded code got 401; our own 60-second cooldown refused a
  request 46 s after the first.

### Documentation and QA pass — 2026-09-25

- **D1 integrity clean**: 3,344 documents = 3,344 summaries = 3,344 `sum:` rows; 0
  duplicate chunk ids; 46 recordings, each with utterances (21,464) and anchors (624), and
  no utterances without a recording; 0 orphan or missing summaries. Channel: every
  `MEETINGS` video in its year playlist (2024=20, 2025=20, 2026=16), thumbnails 54/54,
  captions on all 46 recordings. `qa_numbers.py` unchanged at 16 COVERED / 11 ORDER
  over 44 board meetings, so 2026-09-22 added no flags.
- **The keyterm emit would have crashed at the cap.** Its over-cap branch sorted every
  term by its index entry, and curated terms have none — a KeyError the first time the
  merged list passed 1,000, which the 2026-09-22 packet brought within a meeting of
  happening (877 after it added 311 terms, many of them fleet-lease boilerplate such as
  "Entire Agreement" and "Service Charge Due"). The emit now keeps the curated list
  whole, applies the shape test to indexed terms (so improving stoplists retire old
  junk without touching the index's provenance), ranks the rest by recurrence, and says
  what it drops; the generic-word list gained the contract and job-posting vocabulary.
- **Prompt history hook**: ignores the image-proxy subprocess's prompts, which had been
  logged as user prompts.
- **Audit gate**: `--absent`/`--expect` are repeatable single-name flags; the greedy
  form swallowed the transcript path.
- **Docs**: caption and anchor coverage restated for 46 recordings (TRANSCRIPTION, with a
  new "Candidate forums" section), document count 3,344 (ROADMAP), forums on the timeline
  (README), TOOLING rows for `forum_doc.py`, the uploader's id-first change and the audit
  flags, PROMPT_HISTORY brought current.

### Meeting 2026-09-22 end to end; the LWV candidate forum as a document — 2026-09-25

- **2026-09-22 Regular Meeting ingested through chapters**: 33 documents (R2, D1, 15
  Office previews, 33 deep-link ids), 33 three-tier summaries, TelVue 1047541 on YouTube
  as `bao5FaflxhI` in the 2026 playlist, transcript, captions, 24 authored chapters
  (numbering valid, every discussed item covered), description pushed. Six trustees
  present; Philippart absent (the chair: "I'm forgetting that Nancy's not here").
- **26 diarized clusters, six named by the identifier, all resolved from evidence.** The
  chair's voice split into A+B+C (one sentence spans two clusters at 45:44); Principal
  Ryan Brinks landed in Trudel's cluster and Melissa Prowse in Melton's; the Six Rivers
  land-protection director sat across Jansen's and Alic's clusters; two students shared
  the podium during one public comment (an `utterance_splits` cut at the word). Student
  representatives are spelled from their name plates (frames at 1:11:17 and 1:13:57:
  `Shyanne Kurzynski`, not the STT's "Cheyenne Kerszynski"). Spec and notes in
  `transcription/examples/2026-09-22/speakers.json`; audit 0 flags, 0.0% unattributed.
- **The July 2026 check register opened FY27 in tsd-checkregister**, whose dashboard
  derived a `FY11-FY27` download link while the workbook and the published-figures check
  both hardcoded FY26 — fixed there (workbook named from the data, link-vs-file check).
- **League of Women Voters forum, 2026-09-24 (Vimeo 1230311838, 1:02:08)** transcribed
  and delivered as `~/Desktop/Troy/TSD/2026-09-24 Troy School Board Candidate Forum -
  League of Women Voters.{docx,pdf}` (15 pp, 7 questions, 85 lines). New reusable
  builder `transcription/forum_doc.py` (python-docx + headless-Chrome PDF) with the
  edition's spec, keyterms and hand-off repair script under
  `transcription/examples/lwv-2026-09-24/`. Five clusters = moderator + four candidates;
  fourteen moderator hand-offs were glued onto candidates' clusters or misheard
  ("Masada", "Ms. Gummel") and are repaired by index-asserted edits that move a fragment
  only when the person named speaks on the other side of the boundary. Not uploaded to
  the channel or the site: the League's usage restriction is the owner's call.
- **The forum is on the channel and the site (owner's decision, same evening)**: 1080p
  from the Vimeo HLS (`-N 8` pulled 2.3 GB in under a minute) uploaded as `Nv1yNV4Mwos`
  with a hand-written description (questions as chapters), in the 2026 playlist, caption
  track pushed, poster frame as the thumbnail. D1 rows under
  `2026-09-24 | Meet the Candidates Night - League of Women Voters of Troy` (85
  utterances, 10 chapters) from the *repaired* utterances with their cluster letters, so
  the uploader's resolver still applies the spec. `/api/meetings` now unions
  recordings that have no BoardDocs documents (docs=0, no BoardDocs link) and the list
  reads "recording" for them. `upload_videos.py` prints the video id **before** the
  thumbnail step, which used to exit — and lose the id — when a stream has no crest card
  and no `--date` was given.
- **The 2024 forum joined the site too** (owner's request): its transcript exists only as
  the delivered .docx, so `[m:ss] Name: text` lines and the question list were parsed
  back into an AssemblyAI-shaped transcript (one letter per name; ends = next start) and
  loaded under `2024-09-25 | Meet the Candidates Night - League of Women Voters of Troy`
  (143 lines, 12 chapters). `qQarjWMwXTI` got a real description, a caption track and its
  2024 playlist slot; it stays unlisted. Spec and chapters under
  `transcription/examples/lwv-2024-09-25/`. A Facebook post for the 2026 forum, per
  question and candidate, is drafted on the Desktop.
- **Gotchas**: `audit_attribution.py --absent NAME <transcript>` swallows the transcript
  path (nargs) — put the transcript first. `yt-dlp` on the Vimeo HLS ran at ~470 KB/s
  tonight, five times the rate the notes expected. The image-proxy hook's subprocess
  prompts were logged into `docs/PROMPT_HISTORY.md` by the prompt hook; reverted.

### 2026-09-01 attribution corrected: Alic was cluster F, Melton was merged into Zendler's — 2026-09-04

- **The owner's read was right: the trustee labelled Audra Melton was Emina Alic**, and
  Alic was not absent. A frame grab from the middle of her long turns shows the name
  plate `EMINA ALIC, Board Vice President`; her lines (a junior daughter at Troy High,
  an 8th grader's Algebra packet, "in all of these years") match Alic's earlier
  transcripts, not Melton's. 138 utterances relabelled.
- **Melton was in the room the whole evening**, merged by the diarizer into cluster E
  with Stephanie Zendler. Separated with ECAPA speaker embeddings seeded from camera-
  confirmed turns (her in-state-PD remark, which Zendler then echoes as "what Audra
  was saying"; "in my experience as an administrator"; the son-and-homework story):
  64 utterances to Melton, plus 8 to DiPilato and 4 to Philippart that the diarizer
  had dropped into E. Four utterances change speaker mid-way and are cut at the word
  boundary. Six of seven trustees attended; only Potts was absent.
- **Tooling**: `speakers.json` gains `reassign` (name → utterance start_ms list) and
  `utterance_splits` (start_ms, at_ms, after); `transcribe_meeting.namer` is now the one
  resolver, imported by `upload_transcript.py`, `audit_attribution.py` and
  `anchors/prep_meeting.py` — each had its own copy, which is how the gate reported
  Melton MISSING after the respec and the anchor input carried zero Melton lines.
- **Pushed**: D1 `transcript_utts` (1,114 rows), the YouTube caption track, the
  `transcripts/` deliverables, and the Facebook notes draft (seven attributions).
  Lesson recorded in TRANSCRIPTION.md: grab a frame before writing a mapping.
- **Docs**: the corrected spec, the attributed transcript and the split scripts are
  committed as the worked example `transcription/examples/2026-09-01/` (with a README
  of the order they ran in); TOOLING rows for the transcriber, uploader and audit gate
  name the new spec fields and the shared resolver; the transcription checklist gains
  the frame-grab step; ROADMAP records the correction and two follow-ups (make the
  split a tool; two older lines that contradict their speaker).

### Documentation and QA pass — 2026-09-04

- **The two newest videos were in no playlist.** Nothing in the new-meeting chain touched
  the year playlists after they were built by hand in August; 2026-08-18 and 2026-09-01 sat
  outside "Troy Board of Education — 2026 Meetings". New `transcription/playlists.py`
  (`--add`, `--sync`, `--dedupe`) adds a video to its year playlist and reads membership first,
  so re-runs cost nothing. Its first sync also surfaced three 2024 meetings whose playlist
  entry was a *different* upload than the one the site, captions and D1 use; the duplicates
  are removed and the tool now reports a same-date twin instead of adding beside it.
- **D1 integrity, per the runbook**: 48,298 chunk rows with 48,298 distinct ids; 3,311
  documents, 3,311 summaries, 3,311 `sum:` rows; 43 meetings with recording, utterances and
  anchors; both Office previews for the new meeting in R2.
- **YouTube**: the 2026-09-01 caption track is `serving`; after processing finished the watch
  page renders all 22 chapters (23 `chapterRenderer` markers).
- **Docs**: season coverage and corpus counts brought to 2026-09-04 (43 videos, 578 anchors,
  556 numbered), the ingest wrapper's default corpus path matched to the Python steps, the
  deep-link generator and playlist tool added to TOOLING.md, and a hand-reconstructed
  session entry in PROMPT_HISTORY.md — the capture hook only fires when Claude is launched
  inside the repo.
- `qa_numbers.py` corpus-wide: 16 COVERED and 11 ORDER flags, all reviewed — procedural items
  folded into a neighbouring chapter, and genuine out-of-sequence agendas.
- Documentation pass: README's document count (~3,300), ARCHITECTURE's deep-link note now
  names `gen_bd_links.py` and the `pfiles` change, `run_meeting.sh`'s header no longer claims
  to upload the video, the transcription checklist gains the playlist and local-transcode
  steps, and the name-in-a-sentence lesson sits with the attribution levers.

### Meeting 2026-09-01 (workshop) ingested; deep links and numbering repaired — 2026-09-04

- **BoardDocs**: 10 documents (13 chunks) — the Enterprise fleet analysis, the
  strategic-planning deck, the 2026–27 enrollment memo and seven MASB/NSBA conference
  captures — extracted, pushed to R2, loaded into D1 and summarized in all three tiers.
  The keyterm index grew 170 → 263 terms (576 sent to the recognizer).
- **Video**: TelVue media 1043840 (3:48:28, matching the listed runtime) downloaded at
  720p and uploaded as `3pJjVfmMOT4` once the refresh token was re-minted (see below):
  typeset crest card (date check 0.979), "English (speaker-attributed)" caption track,
  22 numbered chapters in the description, `recordings` row and 1,110 utterances in D1.
  The 2026-08-18 description was rebuilt in the same push with its new numbering.
- **Transcript**: 1,110 utterances, 9 clusters, 10 speakers named, 0.0% unattributed.
  ~~Five of seven trustees attended (Alic and Potts absent)~~ — wrong; see the
  attribution correction above: six attended, only Potts was absent. The MASB consultant and the
  HR assistant superintendent shared one cluster and are separated by a time split.
  Every name in the per-meeting spec carries the transcript evidence for it. The API
  identifier, run once as a cross-check, got two clusters wrong — it named the trustee
  who refers to "Vital" in the third person "Vital Anne" — so the evidence-based
  `mapping` was applied offline instead. One inference was wrong and is corrected here:
  "Dan is out of town on business… she's got to take care of the kids" (1:34:50) is
  Machesky explaining why DiPilato had to leave early — her husband — not Trudel, who was
  in the room all evening. A first name in a sentence about someone else is not evidence
  of anyone's absence.
- **Chapters**: 22 authored with agenda numbers. `qa_numbers` raises one ORDER flag,
  genuine: a bond contractor item came up during Business Services.
- **BoardDocs deep links had been silently missing since August.** BoardDocs now serves
  attachments under `/pfiles/<UNID>/$file/`; the crawler's regex only knew `/files/`,
  so 2026-08-18 (14 files) and 2026-09-01 (10) recorded no identifiers and the site had
  no "open on BoardDocs" link for either. Regex fixed, both meetings re-walked,
  `bd_links.js` regenerated (52 entries added, none changed).
- **2026-08-18's chapters had shipped without agenda numbers.** The meeting was never
  added to the outline map the numbering pass reads, so `number_anchors.py` skipped it
  with a KeyError and D1 carried bare labels. Numbered now (consent chapter as section
  4, the outline's "MASAB" typo corrected) and re-applied; description rebuild queued.
- **`transcription/anchors/prep_meeting.py`** builds every workdir input the anchor
  tools read — outline, agendas, meetings.tsv, utterances, current anchors — for one
  meeting, from D1 or, before upload, from a local transcript. Nothing had written
  those files for a new meeting since the August rebuild: `brief.py` raised
  FileNotFoundError and three files had to be edited by hand. It also keeps the
  committed outline and meeting list current.
- **`anchors/coverage.py` is now in the repo**, and its "anchored" column works again.
  The docs cited it; it only existed in the gitignored workdir, and it tested each
  anchor's *label* for the agenda number — since numbering moved into `items` and labels
  became clean, every numbered chapter read as unanchored. It now honours `items`.
- **The YouTube refresh token expired** (`invalid_grant`, "Token has been expired or
  revoked"). It was minted on 2026-08-17 while the consent screen was still in
  *Testing*; Google fixes the 7-day expiry at issuance, so publishing the app the same
  day did not extend it — `reauth_youtube.py`'s docstring claimed the opposite. Any
  token minted before the switch has to be re-minted once after it.

### Meeting 2026-08-18 ingested end to end — 2026-08-21

- **BoardDocs**: 14 documents extracted, chunked (185 chunks), pushed to R2 and
  summarized. Three were `.doc` files that would have been skipped outright a day
  earlier, and the new OCR fallback fired on two PDFs.
- **Check register**: the June 2026 register handed to `tsd-checkregister` — 1,574
  rows, parsed total $16,866,250.64 against the same figure printed as the PDF's own
  TOTAL REPORT. Dataset 227,066 → 228,640 lines, 155 → 156 registers.
- **Video**: TelVue media 1041694 (1:11:25) → YouTube `ciIdYBDoQjw`, transcribed to
  358 utterances, captions uploaded, 16 authored chapters, transcript and anchors in
  D1.
- **`scripts/check_register_handoff.py`** reconciles registers in the corpus against
  the check-register dataset and can stage/parse new ones; step 7/7 of
  `ingest_meeting.sh`, report-only. A parsed total that disagrees with the printed
  TOTAL REPORT refuses the append rather than warning.
- **Site**: a document whose title says "check register" now links to
  tsd-checkregister — prose summarization has a ceiling on 1,500 rows of payments.
- **`transcription/name_unknown_speakers.py`** names clusters the identifier left as
  letters, by reading the chair's introduction out of the transcript.
- **`scripts/keyterms_index.py`** grows the speech-to-text vocabulary from each
  meeting's own packet, with provenance per term. `run_meeting.sh` refreshes it
  before transcribing.

### The 489 documents the archive could not read — 2026-08-21

- **The corpus is fully scanned: 3,287/3,287 extracted, indexed and summarized**,
  reconciled both directions against D1 with zero drift. It was 2,798 that morning.
- **489 documents had never been parsed at all** — no text, no chunks, no summary,
  invisible to search — and nothing reported them, because a file with no extractor
  is logged once to `_text/_skipped.txt` and never counted again. Another 92 held
  text that was present and worthless. 1.78M characters recovered.
- `extract_all.py` gained `.doc` (macOS `textutil`), legacy `.ppt` (`soffice`),
  images (`tesseract`), image-bodied `.docx`, magic-byte sniffing for wrong
  extensions, and an OCR fallback for PDFs with no usable text layer.
- **`summarize.py`'s `TEXT_CAP` was still 6,000** — the cap the entire
  re-summarization campaign existed to undo. It never touched the campaign (that
  path reads `_text/` directly), but it truncates every *newly ingested* document,
  and would have discarded 923,462 of 1,899,424 recovered characters. Raised;
  batching now packs by characters instead of a fixed document count.
- Full listing with cause, fix and outcome per document: `docs/parse-gaps/`.

### Re-summarization campaign complete — 2026-08-21

- **All five campaigns done**: fanout 26/26, remainder 76/76, wave2 121/121,
  orphans 4/4, packets 151/151 — 720 document urls, median `verbose` 10,489 chars.
- **Eight documents read as done and had never reached D1** — the FY24/FY25 budget
  books, the 0623/0624 ACFRs, the 0623 single audit, the end-of-audit letter. `done`
  is derived from the output file existing, so no counter could see it. Stored and
  verified.

### Both YouTube backlogs drained; agenda numbering corrected — 2026-08-19

- **All 41 descriptions rebuilt and all 10 remaining thumbnails set.** The armed
  drain fired at the 03:34 EDT quota reset: 40 descriptions pushed, then the
  thumbnail drip cleared 10/10 — the rolling per-user cap on `thumbnails.set`
  had recovered on its own after ~20 hours of leaving it alone, which is what
  the one-at-a-time drip was for. `thumbnails.py --audit` reads 51/51 crest
  cards, no WRONG.
- **Seven anchors carried the wrong agenda number while QA read clean.**
  `qa_numbers.py` reported 0 EXISTS / 0 UNIQUE / 0 SEMANTIC because every wrong
  claim shared a word with the item it named — "**Closed** session" numbered
  4.D, *"Schools **Closed** to Open Enrollment"*; a furniture purchase numbered
  2.B, *"State Schools of Character - Larson **Middle School**"*. Corrected in
  `authored/` and D1, and shipped with the same push rather than costing a
  second one.
- New **ORDER** pass finds that class: a board taking a section out of sequence
  moves it and stays there, so categories still run forward on both sides; a
  number on the wrong chapter leaves one anchor below the anchors on *both*
  sides of it. A sentinel past the last anchor catches a meeting ending below
  where it had got to. Ten flags remain, all checked by hand and all genuine
  reordering — ORDER is an eyeball flag like SEMANTIC, not a gate that reads zero.
- **`push_desc.d1()` no longer turns a bad minute into a bad meeting.** It was
  one unchecked `json.loads(...)[0]["results"]`; wrangler reports transient
  errors on stdout, so the parse raised a bare `KeyError` with no cause and
  2024-01-16 sat queued overnight. It now checks the return code, says what
  happened, and retries — the date pushed first try the next morning.

### Every board video carries the district's crest card — 2026-08-17

- 62 thumbnails set; 82 of 86 board videos now show the crest card, verified
  against the live CDN rather than the push's own success count.
- **The cause was a fixed frame grab.** The city broadcast opens on a City of
  Troy bumper ("City of Tomorrow, Today / 1955") and cuts to the crest card only
  afterwards — sometimes at 2s, sometimes at 21s. `upload_videos.py` grabbed
  `-ss 2`, so a late cut kept the bumper: one undated, byte-identical city
  graphic on 52 videos, with 13 more showing a stray meeting frame.
- New `transcription/thumbnails.py` **finds** the card instead of assuming it —
  scans the opening at 2 fps against `assets/tsd_card_base.jpg` and lifts a hit at
  full resolution (10 videos; that artwork is the district's own, so its
  date/time/address are the ones that aired). Where none airs — no Workshop or
  Retreat ever shows one — it retypesets the base card's header/date/time lines.
- `verify_date()` reads the date back off every finished card and scores it
  against the meeting's own date: 62/62 passed (typeset 0.97–0.99, extracted
  0.78–0.93). It earned its place immediately, catching a frame lifted mid-fade
  and a 2023-era striped card that could not be validated and was typeset instead.
- **Start times come from the BoardDocs folder names, never a default.** A
  7:00pm assumption would have mislabelled five cards: 2023-06-13 (7:30 PM),
  2023-07-18 and 2024-07-16 (9:30 AM), 2023-08-15 and 2024-08-20 (6:00 PM), and
  2026-07-22 (1:00 PM). Two workshops with no record carry a blank time row
  rather than an asserted hour.
- **The public listing was not the universe.** `yt-dlp` on `/videos` returned 64
  videos; the authenticated uploads playlist returned 357. The real inventory was
  86 board videos needing 66 cards, not 57 needing 39 — nine 2023–24 workshops,
  two standing meetings and seven unlisted recordings were invisible until the
  token existed. Scope drawn from an unauthenticated listing must be re-derived
  once credentials do.
- Left alone deliberately: two Meet-the-Candidates forums and one advocacy clip
  (not board meetings, so a "REGULAR MEETING" card would misdescribe them), and
  `_ZMz5-A7Pl4`, a 2025-03-08 upload stuck in `processingStatus: processing` with
  `duration: P0D` and no thumbnails ever generated.
- Adds `reauth_youtube.py`: the stored refresh token had expired, because the
  OAuth consent screen is still in *Testing* — Google expires those weekly.
- Prior thumbnails were backed up before any overwrite.

### Every inbound text is logged and shown in /admin — 2026-08-11

- New `sms_inbound` table (`schema/0014_sms_inbound.sql`) and an **Inbound texts**
  panel in `/admin`, showing sender, message, who handled it, and what we replied.
- Records all four dispositions: `local` (handled here), `relayed` (a peer took
  it), `relay_failed` (peer unreachable or rejected the signature), and
  `unrouted` (nobody claimed it — a 403 and no reply). `unrouted` is the row type
  most worth having, since those messages were previously invisible everywhere
  except Twilio's own console, precisely because nothing claimed them.
- Required lifting the command grammar out of the request handler into
  `ownerCommandReply()`. Every branch used to `return twiml(...)` directly, so
  there was no single point where the outcome was known and therefore nowhere to
  log it. Branches now return a string and the handler logs once before replying.
- Logging is best-effort and swallows its own errors: a failed insert must never
  turn a working reply into a 500.
- `from_number` is stored in full, unlike `tsdfeedback-2026`'s copy which hashes
  it. Hashing is right there — its subjects are survey respondents and it only
  needs to correlate. Here the panel already lists registrants' numbers, sits
  behind 2FA, and has one user; a log whose sender you cannot read does not
  answer the question you opened it to ask.
- **Deploy propagation nearly produced a false bug report.** Two of the first six
  test messages did not log, which looks exactly like a dropped write. They had
  hit pre-deploy isolates with no logging code at all. A clean 12-of-12 run
  minutes later confirmed no loss. Same lesson as the auth sweep: measure, don't
  infer, and not immediately after deploying.

### Inbound SMS becomes a router — 2026-08-10

- A phone number has exactly one `sms_url`, so the project holding it holds *all*
  inbound traffic. `+12489271666` points here, and `tsdfeedback-2026` is about to
  start texting **members of the public** for survey phone verification. Those
  people reply — STOP, questions, the code sent back — and under the old handler
  every one of those hit `From !== twilio_to` and got a silent 403 that the owning
  project never saw.
- New `sms_routes` table (`schema/0013_sms_routes.sql`). The first enabled route by
  priority whose `to_number`, `from_number` and `pattern` all match wins; `NULL`
  means "any". `endpoint IS NULL` handles it here, otherwise it relays.
- **Seeded to reproduce the previous behaviour exactly**, verified after deploy:
  owner `1 999` / `2 999` / `YES 99` / `hello` all answer as before, and a stranger
  still gets 403 when no route claims them. The old hardcoded owner test now lives
  in the data as `from_number='$owner'`.
- **Signature validation stays first and unconditional.** It is the one check that
  cannot be delegated to a peer, because verifying it needs the account auth token
  — which is precisely what peers are not given.
- Relay is an HMAC-SHA256 POST signed over `timestamp + "." + body`, so a captured
  request cannot be replayed. 5s timeout, inside Twilio's ~10s abandonment. A dead
  peer produces a plain apology to the sender, not a 500 and not silence —
  exercised against a not-yet-existing endpoint.
- `/admin/sms-routes` lists (secrets as a length, never a value), creates, updates
  and deletes; `/admin/sms-routes/check` sends a signed probe carrying no message
  and reports whether the peer holds the same secret, distinguishing *secrets
  differ* from *unreachable*.
- A route whose regex will not compile is skipped and logged, never thrown. One bad
  pattern must not take the webhook down for every other project.
- **First match wins, so a broad low-priority pattern silently swallows everything
  below it.** Owner routes sit at 10/20 so a project added at 50 cannot capture `1`
  or `YES 4`. Prefer `from_number` over body patterns: no pattern distinguishes two
  projects that both want the word "STOP".
- Contract for peers, with a verification snippet, in **`docs/SMS_ROUTING.md`**.

### Approve registrations by text — 2026-08-10

- `/register` now texts the owner the applicant's name, email, phone and reason.
  Reply **`1`** to approve or **`2`** to decline, optionally with an id. Twelve
  seconds from submitted form to approved account, measured end to end.
- A bare `1`/`2` acts only when exactly one registration is pending; with several
  it lists them and asks for an id. Guessing would grant archive access to
  somebody never vetted, which no text message takes back.
- **Digits, not words, because of reserved carrier keywords.** `YES`, `START`,
  `UNSTOP` and the STOP family are intercepted on US long codes before a TwiML
  reply is delivered. Observed live: a bare `YES` reached the Worker, validated
  its signature and generated the correct reply, and the reply never arrived —
  no error anywhere, a healthy-looking invocation in `wrangler tail`, and simply
  no `outbound-reply` in the message log. A keyword *with* an id (`YES 4`) passes
  through; only the bare word is caught.
- TwiML replies quote registrant emails, the first user-controlled content to
  reach that XML, so it is escaped now — a stray `&` is enough for Twilio to drop
  the response.
- New **`docs/ACCESS_CONTROL.md`** documents the whole gated path end to end:
  registration → approval → sign-in → question moderation → admin 2FA, both SMS
  reply grammars, the three call sites `twilioReady()` gates, a signed-probe
  recipe for testing the webhook without a handset, and break-glass procedures.

### Admin login is now two-factor — 2026-08-10

- `/admin` takes the admin key **and** a six-digit code texted to
  `bot_config.twilio_to`. The key no longer authenticates anything on its own;
  it gates *sending* the code, which is what stops an unauthenticated caller
  billing SMS and ringing the owner's phone at will. Sessions last 12 hours.
- **The browser no longer stores the admin key at all.** It lives in a JS
  variable for the seconds between requesting and redeeming a code; only the
  expiring session token is persisted. A stolen browser profile is now worth one
  lapsing session rather than the permanent secret.
- `x-admin-key` against `/admin/*` returns 401 by design — there is no bypass
  header, because one would make the second factor decorative. Scripted reads go
  to D1 directly; `assistant/README.md` documents the break-glass insert into
  `admin_sessions` for when SMS is unavailable.
- New tables in `schema/0012_admin_2fa.sql`. Both are read through `env.DB` and
  never `botCfg()`: that cache has a 60s TTL and would let verify read back a
  hash from before start wrote it — a login broken for exactly one minute.
- Codes are single-use, expire in 10 minutes, allow five attempts, and the
  attempt counter increments *before* the comparison so a crash mid-verify
  cannot hand out a free guess.
- **`--file` cannot apply migrations with the current token.** It uses D1's
  import endpoint and fails `Authentication error [code: 10000]` where
  `--command` succeeds against the query endpoint with the same credentials.
- **Deploy propagation is slow enough to fool a verification sweep.** For several
  minutes after `wrangler deploy`, the custom domain served a mix of old and new
  code — old-key requests returned 200 about a third of the time while
  `*.workers.dev` was already consistently 401. Cache-busting and
  `deployments status` (100% one version) both ruled out the obvious
  explanations and pointed the diagnosis the wrong way. **Sample an auth change
  dozens of times over several minutes before believing it.** The final sweep was
  0 leaks in 120 requests.

### Twilio A2P 10DLC approved; SMS staged but not yet armed — 2026-08-10

- **The campaign is VERIFIED** (`CM8330793…`, TCR `CJ6Z6E9`, 0 errors), five days
  after the 2026-08-05 resubmission rather than the 2-3 weeks budgeted. The
  corrected payload — distinct samples, no embedded links or phone, blank opt-in
  keywords, a MessageFlow quoting the live consent checkbox — is what carriers
  approved.
- **`date_updated` is not stamped on the transition to VERIFIED.** It still reads
  `2026-08-05T19:22:20Z`, identical to `date_created`, so the record looks
  untouched even though the state changed. Read `campaign_status`; the timestamp
  is not evidence of anything.
- **Approval arms nothing.** Three separate things still gated SMS: no `twilio_*`
  rows existed at all, the number was still on Twilio's demo responder, and the
  balance ($1.14) was under the campaign's own $2/month fee.
- **The inbound webhook was pointing at `demo.twilio.com`.** Now
  `/api/assistant/twilio/inbound` — and the prefix is the trap. `worker.js` routes
  on `p = url.pathname.slice("/api/assistant".length)`, so the `"/twilio/inbound"`
  in the handler is the *sliced* path, not a URL. Set verbatim from the source it
  404s, failing exactly like the demo URL it replaced: silently, with questions
  stuck in `awaiting_approval`. Probed both paths to confirm (403 vs 404).
- **A real message reached a real handset**: `SM1b57de5d…` → `delivered`, no error,
  $0.0083, Verizon. Sent through the Messages API *before* arming the Worker, which
  separates "is A2P working" from "is my code working" for the price of one
  message. It also settles the `From:` question — sending from the number rather
  than `MessagingServiceSid` does get A2P treatment, so `twilioSend()` is fine as
  written. The message reported `queued` on POST and only `delivered` on the
  follow-up read, which is the documented trap observed live.
- **Arming is staged behind one row.** `twilio_sid`/`twilio_from`/`twilio_to` are
  written; `twilio_token` is held back so `twilioReady()` stays false. That makes
  the flip a single deliberate statement instead of a side effect of a four-row
  batch.
- **`twilioReady()` gates two things, not one.** Besides OTP delivery it drives
  `const moderate = twilioReady(cfgA)` in `/ask`, so arming silently turns on
  question moderation for every user. Worth knowing before deciding it is an
  OTP-only change.
- **Consent is not a phone number on file.** `/otp/start` requires
  `sms_consent === 1`; row 6 carried the fictional placeholder `+12485550199` and
  a NULL consent, and would have kept falling through to email. Moved to the real
  handset with consent and a timestamp.
- Recorded that the auth token **cannot** move to an `SK…` key without a code
  change: `twilioSigValid()` HMACs webhooks with the account auth token, which is
  what Twilio actually signs with, and `twilioSend()` reuses `twilio_sid` as both
  Basic-auth user and URL account.
- Deleted a junk registration (`asdc@gmail.com`, fictional number) after checking
  the predicate hit exactly one row and no sessions or questions.

### Re-summarization campaign — status 2026-08-08

- **`packets` at 58/151; every year from 2017 onward is complete.** 2020, 2019,
  2018 and 2017 all closed out (2017 finished 2026-08-08), so with the four
  finished campaigns the archive is fully re-summarized from **2017 through
  2026**. What remains is 2010-2016: 93 batches / 334 agents, with 2016 at 2/15.
- **Coverage is reconciled across all five manifests, not any one done-count.**
  The per-year check in `docs/RESUMMARIZE.md` keys off the document key
  (`2018_117_…`), never the URL path — packet-era folders carry placeholder
  dates, and tallying by path once reported 2019 complete with six batches left.
- **Working order changed to descend by year, ascend within it.** `pack()` seeds
  one wave per split batch then fills with singles, and past 2018 every remaining
  batch is a split, so `next` kept reaching outside the year in hand. Waves are
  now hand-claimed via `take_lease()` (there is no `claim` subcommand) and run
  January→December inside each year, because a year read in order is legible:
  the March resolution siting a building, the December one moving it, the January
  one correcting a contractor's name.
- **The arithmetic ban still holds — 0 derived, 0 unknown across every batch this
  session** (1,700+ figures over 17 batches). Three batches did fail FABRICATED
  first, always the same way: cross-document figures quoted in connective
  narrative. `validate_fanout.py` checks each figure against *that batch's own
  source*, so "the same buyer that took Section 16 for $3,383,000.00 in March" is
  true, absent from December's packet, and correctly rejected. Fix is to keep the
  connection but make it nominal — "the Section 16 land" — not to drop it.
  Documented with examples in `docs/RESUMMARIZE.md`.

### Documentation of what the packets turned out to say

Two findings worth recording because they resolve questions the earlier summaries
raised without answering:

- **The Early Childhood Center moved sites in Dec 2017, not later.** The Mar 21,
  2017 resolution sited it on "approximately 8 acres of Section 16"; item 8.E of
  Dec 19, 2017 relocates it to the Niles Continuing Education site, creates the
  ECC Fund, transfers $4,700,000 from Capital Maintenance, restricts revenue from
  *any* property sale through 2020-06-30 to it, appoints Barton Malow CM of
  record, and supersedes all conflicting prior resolutions. That supersession is
  why Section 16 could later be sold whole and why the preschool was built at
  205 Square Lake Road.
- **The Jan 2018 "corrected asbestos resolution" is confirmed at both ends.** The
  original (Dec 19, 2017) names NOVA Environmental — the district's abatement
  *consultant*, not a bidder — at "$82,700.00.00" with a doubled decimal. The
  correction substitutes Qualified Abatement at $82,700.00.

### Captions

- **All 41 channel videos now carry the speaker-attributed SRT track.** The final
  15 were pushed 2026-08-08.
- **A pre-flight `captions.list` audit is now the documented first step**, because
  the owed list carried in notes (12) was wrong in both directions: two videos
  believed owed had already landed before an earlier quota 403, and five 2025
  videos had never been captioned and were on no list. `captions.list` is 50
  units against `insert`'s 400 — auditing every video costs about five uploads.
- **Fixed `TITLE_BY_VID` for `42C3J23nSgY`.** It named the 2024-01-16 video
  "Organizational and Regular Meeting" while the channel and `manifest_2024.json`
  both title it "Standing Meeting". The map derives the local `.srt` filename, so
  the mismatch made the script print `MISSING …srt` and skip the video silently
  rather than fail — that video had been uncaptioned since the 2024 backfill.

### Verification

- **Turnstile 403s server-side calls to our own `/api/*`.** `curl`/`urllib`
  against `/api/summary?...` now fails regardless of User-Agent, and returned a
  plausible `0` length before the 403 was spotted — which reads exactly like "the
  summary never stored". All read-back verification goes to D1 directly via
  `wrangler d1 execute --remote`. The column is **`verbose`**, not
  `summary_verbose`; schema is
  `summaries(url TEXT PRIMARY KEY, paragraph, page, verbose, updated)`.
  Recorded in `docs/OPERATIONS.md` and `docs/RESUMMARIZE.md`.
- **The arithmetic ban held across every campaign** — 0 derived and 0 unknown in
  every batch. The one apparent violation was a malformed thousands separator in
  the source (`$3,488.377.00`), not a fabrication.
- **The split path is proven.** Nine split batches ran across the first two
  `packets` waves, up to 7 sections for the Dec 2019 packet, all clean —
  section-notes-then-synthesise preserves figure fidelity.
- **Measured costs recorded in docs/RESUMMARIZE.md.** Agent spend runs ~3.6x a
  batch's source tokens. Cost per agent ranges 1.9 (small documents) to 3.2
  (split-heavy packets); `PTS_PER_AGENT = 4.9` is a ceiling, not an estimate.
  Sizing a split-heavy wave at a split-light rate overshot the 90% release line
  to 96%.
- Three gaps were found by reconciling what *should* have been processed against
  what was: 395 documents in no manifest, 24 catalogued but never batched, and 14
  clean batches misreported as failed. All closed; `stage_campaign.py --dry-run`
  reproduces the reconciliation on demand.


- Assistant: **email sign-in codes are LIVE** via Resend from
  `admin@karpowitsch.org` (domain DKIM/return-path verified 2026-08-03; apex
  MX/SPF untouched — iCloud receiving unaffected). Channel ladder active:
  SMS once Twilio's 10DLC campaign is armed → email meanwhile. First real
  account validated end-to-end (register → approve → emailed code).

- Assistant: optional **Twilio SMS moderation** — with `twilio_*` rows in
  `bot_config`, each question from an approved account holds in
  `awaiting_approval` and the owner gets an SMS with the question; reply
  `YES <id>` / `NO <id>` (signature-verified, owner's number only) or use the
  new `/admin` buttons. Unconfigured, questions flow straight through; failed
  sends degrade to unmoderated instead of stranding the asker.

## [0.18.2] — 2026-08-07

**Correction: the YouTube quota is real, and we exhausted it.**

- Measured consumption for the day is **~20,600 units**, about 2.1x the 10,000-unit
  default — so this project has a raised quota, and the day's work spent all of it.
  Seven `videos.insert` calls account for 11,200 (54%); the rest is ~8,000 in caption
  inserts and updates plus verification reads.
- The 0.16.0 note read the first six uploads succeeding as evidence the ceiling was
  not binding. That was premature: it is binding, just further out than the default
  arithmetic predicts. Once exhausted, **even a 50-unit `captions.list` read 403s**,
  so verification is impossible until reset (midnight Pacific).
- Practical budget for planning: ~1,650 per meeting to publish a video, ~400 for a
  new caption track, ~450 to update one. A full backfill day is roughly a dozen
  meetings, not unlimited.

## [0.18.1] — 2026-08-07

**Caption coverage: the 2024 season was never in the captions manifest.**

- `upload_captions.py` listed 31 meetings — 12 from 2026, 19 from 2025, and **none
  from 2024**. All ten 2024 videos have therefore never carried a caption track, and
  the attribution fixes made to 2024-04-16 and 2024-05-21 had nothing to update.
  All ten are now in the manifest with their titles; a dry run resolves each SRT to
  its video.
- Outstanding caption pushes, all blocked on YouTube's daily quota (403, exhausted
  after the day's seven video uploads and ~20 caption operations):
  the ten 2024 tracks, plus 2025-10-14 and 2026-02-24 whose attribution changed
  today. Their transcripts and site pages are already correct — only the caption
  files lag.

## [0.18.0] — 2026-08-07

**Archive-wide attribution inspection: two trustees were quoted on nights they were absent.**

- Built an attendance table for **96 meetings** by parsing every minutes document's
  roll call, then checked all 41 transcripts against it. Five flags, three of them
  false positives worth recording: Potts (2024-04-16) and Melton (2024-05-21) spoke
  as residents *before* joining the board, and **Alic (2025-10-07) was participating
  remotely** — the minutes say "connected via remote communications", which the
  `present were` list does not contain.
- **Two were real.** On 2025-05-20 and 2025-10-14 the vice president chaired while
  President Philippart was absent, and the identifier — expecting the president to be
  chairing — put 1,437 and 1,759 words in her mouth. Both clusters are Vital Anne;
  on 2025-10-14 the speaker's own opening line is "welcome to the October 14th Board
  of Education meeting. We have 6 of our 7 trustees present". Relabelled.
- **Absence vs remote participation** is now documented as a distinct trap: read the
  whole attendance paragraph, not the roll-call list.

### The 13 unnamed-twin candidates

Six resolved, seven deliberately left alone rather than guessed:

| Meeting | Cluster | Resolution |
| --- | --- | --- |
| 2024-04-16 | C | Karl Schmidt — reads public-comment cards aloud |
| 2024-05-21 | C | Karl Schmidt — "I'll read—", "Just get through it. Okay, moving on." |
| 2025-03-18 | B | Nancy Philippart — calls each trustee for comments (one student line rides along mid-cluster and cannot be split out) |
| 2025-05-20 | B | Vital Anne — opens the meeting alongside cluster A |
| 2025-10-14 | B | Vital Anne — "Resolution passes.", "Mr. Haupt." |
| 2026-02-24 | B | Vital Anne — recognitions floor management |
| 2024-04-16 | D | left — interjections mixed with a student's remarks |
| 2024-12-17 | F | left — chair vs Hauff unresolved |
| 2025-02-25 | D | left — a recognitions reader the minutes do not name |
| 2025-04-22 | E | left — mixed, includes a roll-call "I'm here." |
| 2025-12-16 | F | left — reads honoree names; reader vs chair unresolved |
| 2026-01-20 | C | left — merged: chair's roll calls plus a trustee's "Support." |
| 2026-04-21 | B | left — chair-like, but the adjacency points at Machesky |

- Unattributed after the pass: 0.0% on 2025-03-18, 2025-05-20 and 2026-05-19; 1.4%
  on 2026-02-24; 9.2% on 2025-10-14.
- **Pending:** the 2025-10-14 and 2026-02-24 caption tracks — YouTube's daily quota
  hit 403 mid-run. Everything else is pushed.

## [0.17.1] — 2026-08-07

**A second form of the split-cluster failure, which the earlier fix cannot catch.**

- On 2026-05-19 `Speaker B` was President Anne's own voice split into a second
  cluster — 35 short floor-management turns that alternate with cluster A rather
  than converse with it, on a night the minutes record Anne presiding. Fixed by
  override; her share goes 2,243w → 2,358w.
- The distinction that matters: `clean_mapping()` merges twins the identifier
  *named* (`Nancy Philippart - 1` / `- 2`). When it names one twin and leaves the
  other unlabelled, there is no suffix to strip and the twin ships as a bare
  `Speaker` letter. Only an explicit override fixes that.
- A scan of all 41 transcripts finds **13 clusters with the same profile** (≥12
  turns averaging ≤6 words). They are *not* uniformly chair twins: sampling the
  content shows some are the chair (2024-04-16 reading public-comment cards,
  2025-10-14 calling on a trustee), one is a student introducing herself by name
  (2025-03-18, "my name is Vanessa Liu"), and several are recognitions readers.
  Each needs its own evidence pass; blanket-merging would fabricate attributions.
- Also named 2026-05-19's award nominator from the minutes — Rebecca Roy, who
  nominated honoree Matt Snitgen — via a timestamp split rather than labelling the
  whole cluster, since its last turn is a different voice.

## [0.17.0] — 2026-08-07

**The 2025 season is whole: Feb 11 rejoined from its two part uploads.**

- The Feb 11 workshop existed only as two YouTube parts, and **TelVue has no Feb 11
  recording at all** — its catalogue jumps from Jan 21 to Feb 25 — so there was no
  pristine single source to re-download. Both parts were pulled at full quality and
  rejoined losslessly (concat demuxer, stream copy) into one 4:02:26 video, uploaded
  as `1-P9EUyx9N0`. The minutes record the workshop running 6:00 p.m. to 10:00 p.m.,
  which matches the joined runtime and confirms nothing is missing.
- Re-transcribed as one meeting from the joined full-quality stereo audio (the muxed
  360p track is weaker) using the new **2025 H1 era keyterms**: 12 clusters,
  **7.7% unattributed**, and the identifier's three `Nancy Philippart - N` clusters
  collapse correctly onto one person.
- **All 19 recorded 2025 meetings are now live.** The two part videos remain on the
  channel and can be deleted.
- `docs/TRANSCRIPTION.md` now records that **the TelVue catalogue is the player
  root** — one request with a browser UA returns the station's whole gallery with air
  dates. Bisecting the id space does not work: ids are global across TelVue's
  customers, so nearly every probe lands on another station and returns a blank title.

### Found while enumerating

- **2025-05-06 is on TelVue** (media 951580) but the season notes list it among the
  meetings that "were not televised". That claim is wrong for at least this date; the
  workshop exists in D1 and a recording exists. Not yet transcribed.

## [0.16.0] — 2026-08-07

**The 2025 season is published — all six TelVue-only recordings are on the channel.**

- Uploaded, wired and captioned in one pass: Jan 21 organizational (`sTzIheFJq-A`),
  Feb 25 (`uhNHN8v5O2g`), Mar 8 Winter Retreat (`ePCmC8TTgrw`), Oct 14
  (`cjjyxD3_Z8A`), Nov 18 (`MpmAQMClpiA`) and Dec 16 (`t1a1rKAYn4E`). Titles follow
  the channel convention, `YYYY-MM-DD - Troy (MI) School District - Board of
  Education - <Kind>`, taken from the staged filename so they match exactly.
- **18 of the 19 recorded 2025 meetings are now live** with embed, chapters, named
  transcript and an "English (speaker-attributed)" caption track — verified through
  the Data API, one track per video, 6 of 6. Only Feb 11 stays off: it exists on the
  channel as two part uploads rather than one recording.
- The day's quota absorbed six `videos.insert` (1,600 each), six thumbnails and
  thirteen caption pushes. **Corrected in 0.18.2:** this was read at the time as
  the 10,000-unit ceiling not being binding. It is binding — the project simply has
  a raised quota, and later work in the same day exhausted it.
- `manifest_2025.json` now records every meeting's real `yt:` source, and
  `upload_captions.py` carries all six new videos.

## [0.15.1] — 2026-08-07

**Cleared the split-cluster artifact out of everything already published.**

- The nine 2025/2026 transcripts carrying `Nancy Philippart - 1` / `- 2` labels
  (and 2025-11-18's nine `Unknown - N` clusters) were regenerated offline from
  their stored transcript ids, so `clean_mapping()` now normalises what ships.
  2025-11-18's unplaceable clusters correctly fall back to Speaker letters
  instead of a fabricated "Unknown" name.
- **`upload_transcript.py` had its own `namer()`** reading the raw mapping, so
  fixing the transcriber alone would have left the site serving the artifact
  after the deliverables were clean. It now shares `clean_mapping`. Seven live
  meetings re-uploaded; `/api/recording` verified artifact-free on all seven.
- Deliverables in `transcripts/` and the staged SRTs in the YouTube upload kit
  refreshed for all nine. Caption tracks re-pushed for the seven with videos —
  two updated, and five that turned out never to have been pushed at all, which
  also clears five of the queued 2025 caption backlog.
- 2025-02-25 and 2025-11-18 remain local-only: they are TelVue recordings whose
  videos are still staged for upload, so they have no D1 rows and no captions.

## [0.15.0] — 2026-08-07

**The rest of the 2024 season, and a vocabulary per era.**

### Meeting recordings — 2024 complete

- The five first-half meetings — Jan 16 (organizational), Feb 27, Mar 19, Apr 16,
  May 21 — are transcribed, audited and live. Every recording the channel holds
  for 2024 is now on the site; D1 goes 29 → 34 recordings.
- Two meetings needed the degenerate-diarization remedy, and one needed it twice.
  Apr 16 came back as **2 clusters for 94 minutes**; full-fidelity stereo at
  `--min-speakers 6` gave 9, and `--min-speakers 14` gave **30 clusters, 24
  named**. Mar 19 returned 4 clusters for 2.5 hours — above the ≤3 flag but
  plainly collapsed — and the hi-fi re-run doubled it. Cluster count has to be
  judged against duration.
- YouTube 403'd the two longest downloads. `-f 140/bestaudio` with retries fixes
  it; overriding the player client does not (it leaves only image formats).

### `era_keyterms.py` — the vocabulary has to match the era

- New: harvests an era's people out of its own board minutes — attendance roll
  calls, movers and supporters, presenters with titles, student representatives,
  podium speakers — and merges them with the base vocabulary. One list per
  six-month era.
- The 2025-26 list does not merely omit older names, it **pulls unfamiliar ones
  toward the district names it contains**: two 2024 meetings produced
  `Ryan Zawislak` and `Brian Zawislak`, Zawislak being a district surname in that
  list, where the minutes say Ryan Stasinski and Brian Fahnestock.
- Run against 2024 H1 it recovered both speakers that had been demoted to
  `Public commenter` for lack of a reliable name: **Brian Fahnestock** (Baker
  Middle School teacher) and **Katie Starn**, whom the chair had announced as
  "Katie Skarn". Run against 2024 H2 it confirmed the other three demotions were
  right — those commenters are named nowhere.

### Fixed — the anchor labeller was eating the first letter of titles

- `^\d[\s.A-F]*` was meant to strip an agenda-item prefix but kept consuming
  letters A-F from the title itself: "4.E. Establish Fund Depositories" became
  "Stablish Fund Depositories", "5.F Food Service Contract" became "Ood Service
  Contract", "2.A Athens Boys Soccer" became "Thens Boys Soccer". A bare `^\d`
  also swallowed the year off "2024 Proposed Bylaws". Now the marker must be
  complete — digits, optional letter, a dot, whitespace — before anything is
  stripped. All ten 2024 meetings had their anchors regenerated and re-uploaded.

## [0.14.0] — 2026-08-07

**The 2024 season opens, and speaker attribution gets a gate.**

### Meeting recordings — 2024 season, first wave

- **Five meetings live**: the newest recorded 2024 regular meetings — Jun 20,
  Sep 17, Oct 15, Nov 19, Dec 17 — transcribed, audited and wired to the site
  with embed, chapters and named transcript. 24 → 29 recordings in D1.
- `transcription/manifest_2024.json` catalogues all 23 board meetings of 2024
  against D1: ten have video on the channel, and 13 (every workshop, both June
  specials, the Jul 16 and Aug 20 regulars) have no recording located anywhere —
  recorded as `src: null` with a note rather than left as a silent gap.
- Two rosters, because the season has two: `speakers_2024.json` and
  `speakers_2024_h1.json`. The 2024 board is the pre-election seven (Schmidt
  president, Anne vice president, Hauff secretary — Melton, Potts and Zendler
  were not seated until 2025), and Business Services passes from Rick West to
  Daniel Trudel mid-year. Each meeting's candidate list was then narrowed to
  who the minutes record as present.

### `audit_attribution.py` — the check that uses evidence the audio cannot supply

- New: speaker word-shares plus four flags — DEGENERATE (≤3 clusters),
  UNATTRIBUTED (>30% of words on bare Speaker letters), **ABSENT** (words
  attributed to someone the minutes record as absent) and **MISSING** (a trustee
  recorded present who never speaks). The last two are checkable only against the
  roll call the minutes print, which is the point.
- It earned itself on the first pass: on Dec 17 the vice president chaired
  because the president was absent, and on two other nights a trustee was out.
  Every out-of-roster name the identifier produced was then run against that
  meeting's minutes — confirming presenters and student representatives,
  correcting what the STT mangled (`Macy Justice` → Maisie Justes, `Kris Bunch`
  → Chris Bunch, `Seo-Wee Kim` → Seowoo Kim), and demoting to `Public commenter`
  the two names it had read off the chair's uncertain announcements.
- `Ryan Zawislak` was the sharpest catch: a student introducing himself on camera,
  pulled toward a district surname that sits in the keyterms vocabulary. The
  minutes name him Ryan Stasinski.
- Unattributed words after the pass: 0.5% / 9.1% / 10.8% / 16.1% / 27.5%.

### Fixed — split-cluster indices were reaching readers

- When one voice diarizes into several clusters, the identifier maps each to the
  same candidate and disambiguates with a trailing index. Those indices were
  being written verbatim, so a reader saw `Nancy Philippart - 1`, `- 2` and
  `- 3` as three speakers. `clean_mapping()` strips the suffix and the clusters
  collapse back onto the one person.
- The same fix rescues the `Unknown` filter, which tested for equality and so
  never caught the `Unknown - 1` the API actually returns.
- **This is a pre-existing defect in published output**: nine 2025/2026
  transcripts in `transcripts/`, their rows in `transcript_utts`, and their
  YouTube caption tracks all carry the artifact. Re-running each meeting's
  `transcribe_meeting.py --transcript-id` is free and offline; re-pushing the
  captions is quota-bound.

## [0.13.0] — 2026-08-04

**The 2025 meeting season, passwordless sign-in, and A2P-compliant SMS.**

### Meeting recordings — 2025 season (and 2026 captions)
- **All 19 recorded 2025 meetings transcribed** (~43 hours; the Jan 14, May 6,
  Jul 15 and Aug 19 meetings were never televised) with the 2025 roster
  (`transcription/speakers_2025.json` — Dr. Philippart chairing). Attribution
  QA'd the same way as 2026: three degenerate-diarization meetings re-run with
  hi-fi stereo + `speaker_options` hints (Jun 3: 2 clusters → 11, 2.7%
  unattributed), nine more fixed by evidence (self-introductions, minutes
  roll-calls, content ownership).
- **12 meetings live on the site** with embed + named transcript + agenda
  chapters. Season state machine-readable in
  `transcription/manifest_2025.json` (src `yt:`/`telvue:`, site-eligibility,
  channel title).
- **`transcription/upload_videos.py`** (new): resumable `videos.insert` +
  2-second title-card `thumbnails.set`, reusing the captions OAuth. Used to
  publish the TelVue full recordings of Jun 3 + Nov 11 (`XM0MoYkdd9g`,
  `kXSehoFagAQ`), replacing the two-part uploads; six more TelVue-only 2025
  videos are downloaded and staged in `~/Downloads/youtube-upload/`.
- **`transcription/upload_captions.py`** (new): batch `captions.insert/update`
  of the speaker-attributed SRTs — all 12 × 2026 videos done (track "English
  (speaker-attributed)"); 14 × 2025 queued. Desktop-app **loopback OAuth**
  (Google's device flow rejects `youtube.force-ssl`); refresh token self-saves
  to tsd-secrets.env. Pending work is **YouTube-quota-bound**: 10K units/day,
  1,600/video upload, 400/caption.
- **Trustee name corrected: Ayesha Potts** (was "Ayessa" — a typo the curated
  roster inherited from two source documents). Fixed in roster/keyterms/specs/
  transcripts/live D1 (179 speaker labels) and burned into the uploaded
  captions. The spoken text was never affected — the two spellings are
  homophones.

### Ask the Archive — auth, moderation, compliance
- **Passwordless sign-in**: registration drops the password (name, email,
  mobile, reason); sign-in texts/emails a 6-digit one-time code (hashed at
  rest, 10-min expiry, 5 attempts, 1 send/min, no account enumeration).
  Channel ladder: **Twilio SMS when the A2P campaign is armed → Resend email
  meanwhile → closed if neither**.
- **Email codes are LIVE via Resend** from `admin@karpowitsch.org` (domain
  verified 2026-08-03; DKIM + return-path in the Cloudflare zone; apex MX/SPF
  untouched — iCloud receiving unaffected). Graph mailer kept dormant (the
  tenant has no Exchange).
- **Twilio SMS question moderation**: with `twilio_*` in `bot_config`, each
  question holds `awaiting_approval` and the owner approves by SMS reply
  (`YES <id>` / `NO <id>`, signature-verified, owner's number only) or /admin
  buttons.
- **A2P 10DLC compliance** (campaign rejection 30909 → fixed): express,
  affirmative, unchecked **SMS-consent checkbox** on /ask with full carrier
  disclosures (frequency, STOP/HELP, "consent is not a condition"); corrected
  campaign payload as a runnable script; **Cloudflare Turnstile** on register
  and sign-in (`scripts/turnstile_enable.sh` sets sitekey+secret atomically in
  `bot_config`; worker verifies `turnstile_token` server-side).
- **/privacy + /terms** pages (plain-language, FoxHall-style), linked from
  registration, /ask footer, and the site footer.
- **Search modes** on the main page: "📄 Document Search" (active) beside
  "🎓 AI Search" with accretion-gradient animated text and a *coming soon*
  pill linking to /ask.

## [0.12.0] — 2026-08-02

**🎓 Ask the Archive** — registration-gated public Q&A answered by a local
Claude Code instance. `/ask`: register → owner approves in `/admin` (admin key)
→ sign in → ask; caps 600 chars, 2 open, 10/day. Worker `/api/assistant/*`
holds users/sessions/questions in D1 (PBKDF2-100k passwords, cookie sessions,
stale-answer retry). `assistant/runner.py` polls outbound from the owner's
machine (no tunnel): Haiku topic gate (strictly Troy SD board business, polite
decline otherwise) → Opus 5 via `claude -p` caged to `Bash(curl:*)` against the
site's own search API, usage streamed and killed past 100K weighted tokens per
question (input x1, cache-write x1.25, cache-read x0.1, output x5 — measured:
a good cited answer ≈ 42K weighted). launchd plist + Mac Mini README included.
Found along the way: the zone WAF 403s non-browser UAs (runner sends one), the
CLI repeats per-message usage on every content block (dedupe before summing),
and the result event's usage is the authoritative session total.

- Singularity polish: the accretion disk now visibly rotates (two sweeping
  density arms + tangential motion streaks, additive blending); the equalizer
  is **real** — a precomputed 12-band spectrum of the actual track (~10 KB of
  derived band energies, no audio redistributed) synced to the YouTube player's
  reported `currentTime`; the footer easter-egg 🕳️ gained a spinning conic
  accretion ring so it catches the eye.
- Batch transcription tooling: `transcription/run_meeting.sh` (YouTube upload →
  transcript → anchors → D1, one command, idempotent), `make_anchors.py`
  (heuristic agenda-chapter generator from transcript transition cues) and
  `speakers_2026.json` (generic identification roster). `transcribe_meeting.py`
  now persists the per-meeting resolved speaker spec (`<base>.speakers.json`)
  so the upload step shares the exact attribution. First batch: the four public
  2026 workshop videos (01-13, 02-03, 04-07, 04-28); regular-meeting videos are
  unlisted and need their IDs supplied.

## [0.11.0] — 2026-08-02

**🕳️ Easter egg: `/singularity`.** A tiny black hole in the site footer leads to a
whimsical explainer page — how the archive works (distilled from the
*BoardDocs, How It Works* write-up: PDF drawing-instructions, the
summary-as-translation-layer trick, `TEXT_CAP`, figure verification), how the
summaries bootstrap the speech-to-text vocabulary ("the paper trail teaches the
ear"), a Shannon compression-is-intelligence primer (after 3Blue1Brown's
*Reinventing Entropy*), and the black-holes-as-ultimate-computers coda
(Bekenstein bound, Lloyd's ultimate laptop). Canvas art: colorful accretion disk
with the corpus's glyphs spiraling in past the photon ring, a retro terminal in
safe orbit, starfield; translucent content panels over it. Background music
(Reznor & Ross, *Painted Sun in Abstract*) plays muted via a hidden **YouTube
embed** — deliberately not re-hosted audio, so playback stays licensed — with a
stylized equalizer and an unmute control. `prefers-reduced-motion` respected;
`noindex`.

## [0.10.0] — 2026-08-02

**Meeting recordings on the site + the transcription pipeline that feeds them.**
Full guide: [docs/TRANSCRIPTION.md](docs/TRANSCRIPTION.md).

- **Site — recording & searchable transcript per meeting.** A meeting page now
  shows its YouTube recording (privacy-enhanced embed) with agenda-item chapter
  chips and the full speaker-attributed transcript; clicking a chapter or any
  transcript line seeks the video to that moment (YouTube widget postMessage —
  no external script). Live search over the transcript with match highlighting.
  New Worker route `/api/recording`; new D1 tables `recordings`,
  `transcript_utts`, `transcript_anchors`. First meeting ingested: 2026-07-22
  regular meeting (439 utterances, 15 chapters, YouTube `v9EHA5_yT-8`).
- **`transcription/` pipeline** (new): `transcribe_meeting.py` — video →
  ffmpeg 16 kHz mono → AssemblyAI `speech_models: ["universal-3-5-pro",
  "universal-2"]` + 361-term `keyterms_prompt` + diarization → native
  speaker-identification (≤10 names/request) with manual `overrides`/`splits`
  reconciliation → txt/srt/attributed outputs (~$0.40 per 85-min meeting);
  `upload_transcript.py` — attributed transcript + hand-tuned agenda anchors →
  D1 (`wrangler --remote`, idempotent). Worked example with verified
  `speakers.json` under `transcription/examples/2026-07-22/`. API drift found by
  probing (docs lag): singular `speech_model` 400s, `min/max_speakers_expected`
  rejected, Slam-1 and `word_boost` deprecated. Key via `tsd_secrets`
  (`ASSEMBLYAI_API_KEY`), never committed.
- `scripts/proper_nouns.py`: roster refresh from the 22 Jul 2026 packet (new
  principals/APs, Kyle Anderson, Gayle Moran, student board reps, Barton
  Malow/Lecole team); new `--dataset` (local summaries-full.jsonl), `--since`
  and `--flat-out` options producing the AssemblyAI `keyterms_prompt` flat list
  (≤6 words/term). Ledger docs always excluded. Snapshot committed at
  `transcription/keyterms/`. Known homophone trap: archival "Gary Hauff" vs
  current trustee "Matt Haupt" (Hauff joined the Oakland Schools ISD board
  June 2026).

- **Corrects a wrong conclusion recorded in the previous commit.** `w2_066` was
  reported as a genuine fabrication — an agent summing bid line items to invent a
  "Bid Total" of 3,488,377.00. That was wrong. The figure **is** in the source,
  printed as `$3,488.377.00` with a period where the thousands comma belongs, and
  the agent not only transcribed it correctly but disclosed the anomaly in its own
  text. The fabrication finding came from probing the source for `3488377`,
  `3,488,377` and `3488377.00` and never for the period-separator form.
- **`validate_fanout.py` now normalises malformed thousands separators.**
  `classify()` stripped `[,\s]` but not a period acting as a separator, so a
  correct transcription of a malformed source figure was classified `derived` and
  requeued **forever** — the batch could never pass, and `next` retries failures
  ahead of real work, so it would have burned one agent per wave indefinitely.
  Only tokens carrying more than one period are touched; a single period is a
  decimal point and stripping it would invent figures 100x too large.
  - With the fix `w2_066` validates clean (25 exact, 1 spaced, 0 derived) and the
    campaign returns to **0 derived, 0 unknown across 7,130 figures**.

- **New `scripts/build_dataset.py` + four downloadable artifacts** (docs/DATASET.md).
  The summaries answered "which document mentions X" well and budget questions
  badly, because prose cannot be summed or trended. Now:
  - `corpus-map.jsonl` (2,798 docs, 0.5 MB gz) — every paragraph summary in one
    file, **~370K tokens**, so a model holds the district's entire board history
    in context and reasons across all of it at once rather than retrieving a few.
  - `summaries-full.jsonl` (3.5 MB gz) — all three tiers; the archive.
  - `figures.csv` (334,163 rows, 8.0 MB gz) + `documents.csv` — every currency
    figure in the source text with its preceding label, ±80 chars of context and
    its chunk id. **Nothing is computed**: `--verify` re-reads each source chunk
    and confirmed all 334,163 amounts appear verbatim (0 unverifiable). Consumers
    do their own arithmetic on rows they can trace, because a derived number in a
    CSV looks authoritative and gets charted.
  - Normalising url/title out of `figures.csv` into `documents.csv` took it from
    132.8 MB to 65.0 MB — the difference between fitting in git and not.
  - Documented the **packet-era gap**: pre-2020 meetings are single bundled PDFs,
    so 2018 and 2019 have 0 budget-*titled* documents despite ~2,400 chunks each.
    The figures are indexed; the titles are not. Filter those years by label, not
    title.

- **`resummarize_queue.py next` now fails closed.** `usage()` returned
  `(None, None)` on any exception and `next` skipped its **entire** headroom check
  when the value was `None` — so an unreadable or malformed usage snapshot
  silently released a full 8-agent wave instead of blocking one. A guardrail that
  disappears when its input is missing is worse than no guardrail, because the
  output looks identical to a wave that was checked and approved.
  - It now also rejects readings it cannot *trust*, in both directions:
    `resets_at` in the past (the hook has not rewritten the file for the new
    window, so the percentage describes the **expired** one — reads high), and a
    snapshot older than 10 minutes (usage continued since — reads low, which is
    the direction that releases work into a nearly-spent window).
  - `--force` / `TSD_QUEUE_FORCE=1` overrides. Forced past an untrustworthy
    reading, the wave is emitted **untrimmed** with a warning rather than sized
    against a number already declared unreliable.
  - Found after a fresh-mtime snapshot reported 88% while its `resets_at` was
    158 minutes in the past; the window had in fact rolled and usage was 2%.
    A fresh mtime does not mean fresh numbers — `resets_at` is the field that
    tells you.

## [0.9.0] — 2026-07-28
Bring the working set under the repo; keep the secrets out of it.

- **The corpus, campaign artifacts and backups now live inside the checkout.**
  `$TSD_BOE_ROOT` defaults to `<repo>/data/tsd-boe-data` (was
  `~/Downloads/tsd-boe-data`), resolved from `__file__` rather than `$HOME`, so it
  follows the checkout instead of assuming one machine's layout. Changed in the
  same **12** modules v0.8.5 touched, so the pipeline cannot half-move.
- **`.gitignore` now decides what reaches GitHub, not folder location.** Committed:
  manifests, `resummarize/<campaign>_out/` (agent output) and
  `resummarize/stores/` (~15 MB). Ignored: `data/` (3.7 GB corpus + 147 MB
  backups) and `resummarize/<campaign>/` batch text (25 MB, regenerable from a
  manifest's urlmap plus the corpus). Agent output is committed on purpose — it
  cannot be rebuilt without paying for Opus again, and the queue derives its
  done/pending state from it, so a fresh clone resumes a campaign correctly.
- **New `tsd_secrets.py`.** Resolves exported env var → `$TSD_SECRETS_FILE` →
  `~/Downloads/tsd-boarddocs-keysandsupportingfiles/tsd-secrets.env`. `summarize.py`,
  `upload_d1.py` and `upload_cloudflare.py` use it, so no pipeline command carries
  `R2PUT_SECRET=<secret>` any more, and a missing secret fails with an actionable
  message instead of an opaque HTTP 403.
- **Secrets and the ingest Worker moved to
  `~/Downloads/tsd-boarddocs-keysandsupportingfiles/`.** `_tsd_ingest/worker.js`
  string-compares an inline `SECRET` constant; with the corpus now *inside* the
  repo, "outside the repo folder" stopped being incidental and became the actual
  boundary keeping that constant off GitHub.
- Docs: README data-layout tree, ARCHITECTURE, OPERATIONS (new "support folder"
  section, secret-free command blocks), TOOLING (new Secrets section), RESUMMARIZE
  (state table now records what is and isn't committed).

## [0.8.9] — 2026-07-28
Fix three path bugs that made a second re-summarization campaign unrunnable.

- **The campaign's three directories were resolved independently and drifted.**
  `validate_fanout.py` takes its batch-text dir from its own `TSD_FAN_IN`, which
  `resummarize_queue.py` never set — so running wave2 with
  `TSD_FAN_MANIFEST`/`TSD_FAN_OUT` left the validator reading the *first*
  campaign's input dir, where none of its batch files exist. It died on
  `FileNotFoundError`, returned no output, and `validated()` read that empty
  result as "no batch is clean".
  - wave2 reported **0 done / 14 failed** when all 14 were in fact **100% clean**
    (2,321 figures, 0 derived, 0 unknown). Because `next` retries failures first,
    the next wave would have re-run 8 known-good batches at ~39 points of a 5-hour
    window while leaving the 107 genuinely-missing ones untouched.
  - All three paths now default off the manifest stem; the queue passes them to
    the validator explicitly; a non-zero validator exit is reported instead of
    being indistinguishable from total failure.
- **`validate_fanout.py` no longer aborts on a missing batch-text file** — it
  returns `NO_SOURCE` for that batch and continues, the same defence the existing
  `KeyError` guard provides.
- **`resummarize_workflow.js` used `process.env.HOME`**, but workflow scripts have
  no Node API: it threw `process is not defined` and killed the run before any
  agent started. Every earlier launch passed `args.dir`, which short-circuits the
  `||` and hid it. Now a literal path, and `next` emits `dir`/`inDir`/`outDir`, so
  a wave launched straight from the queue can't be pointed at the wrong campaign.

## [0.8.8] — 2026-07-27
Fix the v0.8.7 fallback: it was returning a 1-byte body, silently.

- **v0.8.7 shipped a broken transport.** It replayed requests as an in-page
  `fetch()` on the BoardDocs origin. BoardDocs answers those with `HTTP 200` and a
  **one-byte body** (`' '`) — so the fallback "succeeded" while returning nothing,
  and the 200 status meant it never raised. Measured against a *healthy* tenant
  (`vsba/loudoun`), so this is a standing anti-scraping response, not an artifact of
  the outage that was happening at the time.
- **Now uses Playwright's `APIRequestContext`** (`context.request.fetch`), which
  issues through the browser's own network stack and cookie jar. On the identical
  URL: **36,645 bytes vs 1 byte**. Verified against live BoardDocs — byte-identical
  to `urlopen` except a single character in the `info-server` field
  (`Diligent-Secaucus3` vs `…2`, i.e. a different backend in their pool) — and all
  three `--browser` modes re-verified under a simulated 403.
  - Drops the JS + chunked-base64 marshalling entirely; `res.body()` returns bytes.
- **Corrects a wrong conclusion recorded in v0.8.7.** That entry blamed the 1-byte
  body on a degraded BoardDocs. It is unrelated to health — it is how BoardDocs
  answers page-context fetches.
- **Outage scope, measured.** The 2026-07-27 failure was tenant-scoped: every
  `go.boarddocs.com/mi/…` path timed out at 30s with `504`, *including a
  nonexistent Michigan district*, while `vsba/loudoun` served in 0.5s and
  `ca/scusd` returned a fast 404. Documented in OPERATIONS as the way to tell a
  dead shard from a block: fast response of any status = healthy tenant.

## [0.8.7] — 2026-07-27
Headless-Chrome fallback transport, and stop reporting outages as tracebacks.

- **`download_troysd.py --browser {auto,always,never}`** (also `$BD_BROWSER`).
  When BoardDocs blocks the plain HTTP client, the same request is replayed as a
  credentialed `fetch()` executed inside a live headless-Chrome page on the
  BoardDocs origin, so it carries the cookies, headers and TLS fingerprint the CDN
  expects. `auto` (default) engages only after the normal retries exhaust on a
  **401/403/429**, then stays engaged for the rest of the run; `always` uses the
  browser for everything; `never` is the old behaviour. Requires
  `pip install playwright && playwright install chromium` — without it the fallback
  is skipped with a note rather than failing.
  - One browser is started lazily and reused, closed via `atexit`.
  - Verified byte-identical to `urlopen` on both JSON (77,628 B) and a real PDF
    (96,466 B, chunked base64 path), and 4xx maps back to `HTTPError`.
- **Clear failures instead of tracebacks.** A fatal network error now prints one
  actionable line and exits 2, distinguishing a server-side 5xx ("wait, the crawl is
  resumable") from a block ("try `--browser always`"); `KeyboardInterrupt` exits 130.
- **Guard the silent-degradation case.** During a 2026-07-27 BoardDocs outage the
  service returned `504` to plain clients but `200 text/plain` with a **one-byte
  body** to the browser. `list_meetings()` now raises a clear error naming the
  symptom instead of an opaque `JSONDecodeError` several frames deep.

## [0.8.6] — 2026-07-27
Add `scripts/ingest_meeting.sh` — one command to add a new meeting.

- Wraps the six-step incremental ingest (crawl → extract → index → **R2 → D1** →
  Office-to-PDF) plus summary-batch prep, so the two failure modes that produce a
  *silently wrong* result can't be forgotten:
  - always crawls with **`--skip-ingested`**. The crawler's default skip test is
    "is the meeting folder on disk", which is useless on a fresh corpus — it would
    re-download the whole window and get rate-limited before reaching the new
    meeting. This is exactly what killed the daily Action.
  - always uploads **R2 before D1**, because `upload_cloudflare.py --new-only`
    treats "already in D1" as "already in R2" (see v0.8.4).
- `set -euo pipefail`, so it stops at the first failure rather than carrying on with
  a half-ingested meeting. Parses the crawler's `DONE downloaded=N … failed=K` line
  to exit early when nothing new arrived and to warn on partial 403 failures.
- Preps summary batches sized to the actual pending count (read from
  `summarize.py --stats`), then prints the two remaining steps. Generation stays
  manual — it needs Opus. `--no-prep` stops after ingest.
- Options: optional `START_DATE` (defaults to a 45-day trailing window, validated),
  `--dry-run` (crawl plan only, no secret required), `--no-prep`, `--help`.
  Honors `TSD_BOE_ROOT`, `TSD_BATCH_DIR`, `TSD_OUT_DIR`. Requires `R2PUT_SECRET`
  and fails fast, before any network call, if it is unset.

## [0.8.5] — 2026-07-27
Default the corpus root to `~/Downloads/tsd-boe-data`.

- The corpus previously defaulted to `Path.home() / "tsd-boe-data"`, dropping several
  GB of scraped documents directly into the home folder. It now defaults to
  `~/Downloads/tsd-boe-data`, alongside the other working directories.
- Changed in all **12** modules that resolve the root — `download_troysd.py`,
  `extract_all.py`, `build_index.py`, `filter_index.py`, `upload_d1.py`,
  `upload_cloudflare.py`, `summarize.py`, `count_tokens.py`, `extract_legacy.py`,
  `retrieve.py`, `scripts/convert_office.py`, `scripts/proper_nouns.py` — so the
  pipeline can't half-move.
- `TSD_BOE_ROOT` still overrides, and takes precedence exactly as before. An existing
  corpus at `~/tsd-boe-data` needs no re-crawl: move the directory, or point
  `TSD_BOE_ROOT` at it.

## [0.8.4] — 2026-07-27
Finish the 2026-07-22 ingest, and guard the R2/D1 upload-order trap in code.

- **2026-07-22 Regular Meeting is fully live**: 25 documents to R2, 170 chunks to
  D1, 15 Office→PDF previews (corpus total 1,432 → **1,447**), and all 25 three-tier
  summaries stored. Corpus is back to **2,798 docs / 2,798 summarized / 0 pending**,
  across **419 meetings**. Three of the 28 crawled files carry no extractable text
  (2 legacy `.doc`, 1 scanned PDF); since the R2 upload iterates `chunks.jsonl`,
  those are neither searchable nor in R2 and remain reachable via BoardDocs only.
- **Upload-order bug, now guarded.** `upload_cloudflare.py --r2 --new-only` decides
  what to push by asking D1 and treats "already in D1" as "already in R2". Running
  `upload_d1.py` first therefore makes every new doc look uploaded, silently pushing
  nothing to R2 and leaving the viewer to 404. Documented in v0.8.3's runbook; now
  enforced at both ends:
  - `upload_d1.py --new-only` prints an ordering reminder when it has new rows
  - `upload_cloudflare.py --r2 --new-only` flags the ambiguity when it finds nothing
    new, instead of reporting success
- **New `upload_cloudflare.py --meetings LIST`** — recovery path that filters by
  comma-separated, case-insensitive substrings of `"<meeting_date> <source path>"`
  and ignores D1 entirely, so a meeting can be re-pushed to R2 after the trap is
  sprung: `--r2 --meetings 2026-07-22`.
- Docs: corrected corpus counts (`README` ~2,800 docs, `TOOLING` 1,447 converted);
  de-pinned the summary model to "Claude Opus"; documented that `--store-dir` must
  run *after* chunks reach D1 (`/summaryput` reads chunk metadata to build `sum:`
  rows); added an OPERATIONS section on writing small summary batches inline rather
  than through the subagent fan-out, and one on rebuilding the local corpus — which
  is disposable, unlike D1 and R2.

## [0.8.3] — 2026-07-26
Remove the GitHub Actions. BoardDocs blocks the runner IP, so CI ingest can't work.

- **Removed** `.github/workflows/update-boarddocs.yml` and
  `.github/workflows/verify-boarddocs.yml`. Ingest and the drift check are now run
  locally, on demand — see [docs/OPERATIONS.md](docs/OPERATIONS.md).
- **Why**: v0.8.2 correctly diagnosed the wasted re-crawl and fixed it, but the fix
  proved the remaining problem is not volume. With `--skip-ingested` the runner
  loaded the 418-meeting skip set, skipped the 33-document 2026-06-16 meeting, and
  reached the new 2026-07-22 meeting **5 seconds** into the crawl — then still took
  `403 Forbidden` on `list-files` for nearly every agenda item. The identical crawl
  from a home IP completes with **zero** 403s. BoardDocs is blocking the datacenter
  IP itself, so no amount of pacing or retry makes CI ingest viable.
- `download_troysd.py` keeps `--skip-ingested` — it's still useful for crawling from
  a machine that doesn't hold the corpus. Docstrings reworded away from CI framing.
- Docs updated: `README`, `docs/TOOLING.md`, `docs/ARCHITECTURE.md`, and
  `docs/OPERATIONS.md` (the "Daily update Action" runbook is replaced by an
  "Adding a new meeting" one, plus a note on why it isn't automated).

## [0.8.2] — 2026-07-26
Make the CI **crawl** incremental, not just the upload — the daily Action had
never ingested a document.

- **Bug**: every `update-boarddocs` run since v0.8.0 reported success with
  `new_docs=0` and skipped the upload steps. The crawler decides what to skip from
  **local meeting folders**, and the runner's workspace is empty every run
  (`0 meeting folder(s) already saved locally`), so it re-downloaded the entire
  45-day window daily. BoardDocs 403s the runner IP partway through — the 2026-07-24
  log shows 16 files fetched, then `403 Forbidden` on everything after, including
  both the 2026-06-16 Special and the new **2026-07-22 Regular** meeting
  (`DONE downloaded=16 skipped=0 failed=12`). The v0.8.1 retry/backoff was active and
  still lost; the fix is to stop making the requests at all.
- `download_troysd.py`: new **`--skip-ingested`** — seeds the skip set from the live
  site's public, read-only `/api/meetings` (env `TSD_MEETINGS_URL`) in addition to
  local folders, so a throwaway workspace skips meetings already in D1. New
  `meeting_key()` normalizes the folder-name round-trip (`7:00 PM` on BoardDocs vs
  `7 00 PM` in D1) so the two spellings compare equal. Falls back to local-only
  skipping with a warning if the endpoint is unreachable; `--recheck` still forces a
  full re-walk.
- `update-boarddocs` Action crawls with `--skip-ingested`, cutting a typical run from
  ~40 documents to just the new meeting; `BD_DELAY` raised `0.6` → `1.0` now that the
  request count is small.
- Fixed the always-blank `Detected new docs:` log line — it read
  `steps.detect.outputs.new_docs` from inside the step that sets it.
- Crawled the missed meetings locally (home IP is not blocked): **2026-07-22
  Regular Meeting, 28 files downloaded**. 2026-06-16 Special has no public files.
  (Ingest of that crawl completed in v0.8.4 — 25 of the 28 files carry extractable
  text and reached D1/R2.)

## [0.8.1] — 2026-07-15
Harden the crawler against BoardDocs rate-limiting.
- `download_troysd.py`: all BoardDocs HTTP now goes through a `_send()` wrapper with
  **bounded retry + exponential backoff (jittered)** on the intermittent
  `403/429/5xx` BoardDocs throws at automated clients (seen on the CI runner IP for
  `list-files`), plus an optional per-request delay. Env-tunable: `BD_RETRIES` (4),
  `BD_BACKOFF` (2.0s), `BD_BACKOFF_CAP` (30s), `BD_DELAY` (0s).
- `update-boarddocs` Action crawls with `BD_DELAY=0.6`, `BD_RETRIES=5` to pace the
  datacenter-IP crawl under the limiter.

## [0.8.0] — 2026-07-15
Corpus fully summarized, and a daily incremental ingest Action.
- **All 2,773 documents summarized** (2010–2026): the three-tier Opus backfill is
  complete — **0 pending**. Ran as budget-paced 150-doc drips, oldest years last.
- **Office → PDF conversion complete**: all **1,432** DOCX/PPTX source docs have
  preview PDFs in R2 (`scripts/convert_office.py`, resumable done-list).
- **Daily ingest Action** — `.github/workflows/update-boarddocs.yml`: crawls a
  trailing window of recent meetings → extract → chunk → uploads **only new** docs
  to D1 + R2 → converts new Office docs to PDF. New docs land **without a summary**
  (`pending`); it opens/updates a GitHub issue reminding to run the local Opus drip.
  **Ingest-only** — summaries are not generated in CI (that needs Opus). Requires a
  single repo secret, `R2PUT_SECRET`; no Cloudflare API token / wrangler login.
- **Idempotent `--new-only` uploads**: `upload_d1.py --new-only` and
  `upload_cloudflare.py --r2 --new-only` upload only urls not already in D1
  (`chunks` is an FTS5 table with no unique constraint, so a blind re-insert
  duplicates rows). Backed by a new guarded **`GET /urls`** endpoint on the
  `tsd-ingest` worker.
- Docstrings/docs refreshed: `build_index.py` no longer claims Workers AI / Vectorize
  embedding (search has been D1 FTS5 since v0.4).

## [0.7.0] — 2026-07-05
Meeting browse + acronym search (Tier-2), and time formatting.
- `worker.js`: bidirectional **acronym/synonym expansion** in `ftsQuery` (RIF, IEP, ISD, CTE, MTSS, GSRP, RFP, MOU, SPED, SEL, ELL, PD → FTS phrases); new `/api/meetings` + `/api/meeting` endpoints.
- `public/index.html`: **📅 Browse meetings** timeline (year-collapsible → meeting → its full document set); meeting times shown as `7PM` / `6:30 PM`.
- Decision/outcome badges evaluated and **not built** — vote data is motion-level in ~130 sparse minutes docs; item docs carry blank vote templates (no reliable per-doc signal).

## [0.6.0] — 2026-07-05
Search filters, BoardDocs deep-links, and a corpus date fix (Tier-1).
- **Document-type filter** (Resolution / Financial / Budget / Policy / Presentation / Contract / Other), **sort** (relevance / newest / oldest), **group-by-meeting** — all URL-synced and on the MCP `search` tool.
- **Meeting-type** toggle (All / Regular / Workshop / **Special** = the other types) + **year** multi-select; viewer **Back** returns to the prior results (history state + URL sync).
- **BoardDocs deep-links**: `bd_links.js` generated from `boarddocs_unids.json` (100% doc coverage), bundled into the worker; each result gets a "View on BoardDocs" link.
- **Meeting-date fix**: 130 packet-era docs (2010–12 / 2018–19) had placeholder folder dates; `build_index.py` now recovers the real date+type from the filename (`022718RegMtg`), and D1 was backfilled.

## [0.5.0] — 2026-07-05
Summaries at scale + summary-driven search.
- **Three-tier summaries** (paragraph / single-page / verbose) generated locally with **Opus 4.8**, stored in a D1 `summaries` table; viewer pill-toggle + `/api/summary`. `public/summaries.json` retired.
- **Search leverages the verbose summary**: `/summaryput` writes a `sum:<url>` FTS row so a doc surfaces on its clean summary text; results de-duplicated per document.
- Tooling: `summarize.py` (`--prep-batches` / `--store-dir`, resumable pending-flag) + `scripts/summaries_workflow.js` (Opus fan-out, one agent per batch); ingest worker `/summaryput`.

## [0.4.0] — 2026-07-05
Dropped Workers AI + Vectorize; **search is now D1 full-text (FTS5 / BM25)** — free tier, no neuron cap.
- `worker.js`: D1 keyword search; `/doc` serves R2 objects **same-origin** (fixes the cross-origin PDF embed / "Object not found").
- `wrangler.toml`: `DB` (D1) + `MEDIA` (R2) bindings; AI + Vectorize removed.
- `upload_d1.py` + ingest-worker `/d1insert` — parameterized batch inserts (no `SQLITE_TOOBIG`).
- Three-tier summaries (paragraph / single-page / verbose) prototyped for 3 docs (`public/summaries.json`) with a pill-toggle viewer; docx→PDF via LibreOffice.

## [0.3.0] — 2026-07-04
Full archive + richer UI.
- **All-years backfill**: all 346 meetings (2010–2026) downloaded, extracted, chunked, embedded, and upserted to Vectorize; source docs uploaded to R2.
- `build_index.py`: added `meeting_type` (Workshop/Regular/Special/…) and `agenda_item` (parsed from filename prefix) to chunk metadata.
- `worker.js`: `search`/`fetch` now return `meeting_type`, `agenda_item`, `meeting_name`, `file`.
- `public/index.html`: result cards with meeting-type badge, formatted date, agenda chip; click-to-open inline **PDF viewer** modal with a summary slot (pending state).
- `upload_cloudflare.py`: R2 uploads via the `tsd-ingest` Worker's exact-key `/r2put` (fixes `#`/`..` filenames the `wrangler` CLI mangled); parallel uploads; Vectorize `upsert`.
- Added `tsd-ingest` throwaway Worker (`_tsd_ingest/`) for embed + exact-key R2 writes.

## [0.2.0] — 2026-07-04
From local tool to hosted RAG site + MCP.
- Repo renamed `tools-troysdboarddocs` → **`tsd-boarddocs`**.
- Restructured as a **Cloudflare Worker + Static Assets** (`worker.js`, `public/`, `wrangler.toml`) after Cloudflare's Git-connect created a Worker (not Pages).
- `build_index.py` → chunk-only (torch-free); embedding moved to **Workers AI `bge-base`** (768-d).
- New: `functions`→`worker.js` routes `/api/search`, `/api/fetch`, `/api/embed`, `/mcp` (remote MCP), else static.
- `upload_cloudflare.py`: embed via `/api/embed` → **Vectorize**; push PDFs → **R2**.
- **WebMCP** (Chrome 149 origin trial) in `index.html` via `document.modelContext.registerTool` (`search`/`fetch`); origin-trial token registered for `karpowitsch.org`.
- Deployed to `tsd-boarddocs.karpowitsch.org`; citation 404s (wrangler `#`-key bug) fixed via the ingest Worker.

## [0.1.0] — pre-2026-07-04
Local-only pipeline (as `tools-troysdboarddocs`).
- `download_troysd.py`, `extract_all.py`, `build_index.py` (local `sentence-transformers` MiniLM), `retrieve.py`, `verify_unids.py`. Local semantic search from the CLI; no cloud services.
