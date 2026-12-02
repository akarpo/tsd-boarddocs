# Facebook meeting notes — format and how to make them

After each board meeting the owner posts notes to the Facebook group **"Troy (MI) School
District Updates for Parents & Community Members"**
(https://www.facebook.com/groups/tsdytroymiupdates/), as **a post plus a first comment**:

- **the post** — a written summary of the meeting, in the format below;
- **the first comment** — the meeting's YouTube description, verbatim: the archive link and
  the timestamped agenda, one line per chapter.

Both are produced as Word files to open, select in full and paste. The source of each post is
kept in this repo as `facebook/<date>.md`; the Desktop copies get deleted after posting (the
2026-09-01 and 09-22 drafts were gone by 2026-10-10), so the repo is the record.

```bash
python3 scripts/facebook_notes.py facebook/2026-10-06.md --date 2026-10-06 \
  --transcript "transcripts/2026-10-06 - Troy (MI) School District - Board of Education - Workshop Meeting.txt"
# -> ~/Desktop/TSD Board Workshop 2026-10-06 - Facebook Post.docx
#    ~/Desktop/TSD Board Workshop 2026-10-06 - Facebook First Comment.docx
```

It runs **after** the whole meeting chain (OPERATIONS), because the first comment is the
YouTube description built from the authored chapters in D1, and the post's quotes are
checked against the attributed transcript.

---

## The post

Read from the posted 2026-09-01 workshop and 2026-09-22 regular-meeting notes on
2026-10-10, which is the authority here — not anyone's recollection of it.

| block | formatting | what goes in it |
|---|---|---|
| Title line | *italic* | `Troy School Board: Regular Meeting, October 20, 2026` (workshop: `: Workshop Meeting, …`; a forum: the forum's own name). Posts through 2026-10-06 used an em dash here; see rule 7. |
| Recording line | *`Meeting Recording - `* italic, link plain | `Meeting Recording - https://youtu.be/<id>` (a forum: `Forum Recording - `) |
| Lede | **bold**, one paragraph | What most of the meeting was about, then the rest in one sentence. Length in plain words ("this three hour, 48 minute workshop"). Remote attendance or an absence only when it is settled (see the rules). |
| Section headings | **bold**, plain language | One per topic, in meeting order. May make the point: "Commencement 2027 moves to weeknights", "The Digital Delusion: three years is too long". |
| Body | plain | Reporting prose. A person's full name on first mention, then the surname (Vital Anne → Anne). Figures as said or as printed in the packet. |
| Lists | `· ` at the start of the line | Purchases, calendars, trustee-by-trustee positions. The middle dot is literal text, not a Word list. |
| Short quotes | inline, in "double quotes" | A phrase or one sentence, attributed in the sentence. |
| Long quotes | own paragraph, *italic* | `"…" (Name)`. One or two per post, for the line that carries a position. |
| Also at this meeting | **bold** heading, then `· ` lines | Public comment (or none), small items, the adjournment time. |
| One important caveat | **bold** heading, then one *italic* paragraph | What the reader should not over-read: a workshop votes on nothing and what comes back when; whose figures these are (the district's slides, a vendor's estimate, pre-Count Day counts); what was withheld. It is about the content, not about the transcript. |

Length has run about 1,700 words for a 2:50 workshop and about 2,000 for a 3:48 one.

## The first comment

Exactly the YouTube description (`transcription/anchors/push_desc.py`'s `build()`), which
the script fetches from D1:

```
Troy School District Board of Education: Workshop Meeting, October 6, 2026.

Full searchable transcript, agenda and board packet:
https://tsd-boarddocs.karpowitsch.org/?meeting=…

Every line is speaker-attributed and searchable, and links to the agenda
item and packet documents it refers to.

Agenda
0:00 1 Call to order; …
0:00:21 2.A Safety and security update: new director Paul Crane introduced
…
Searchable archive of Troy School District board meetings: https://tsd-boarddocs.karpowitsch.org
```

The chapter labels are the "additional summary" — write them (OPERATIONS step 5) as short
descriptive lines, because they are read here as well as on YouTube.

## Rules for the content

These come from errors that were caught, some of them only after publication.

1. **Every quote is in the transcript, word for word.** The script checks each quoted passage
   of four or more words against the attributed transcript and refuses (exit 1) when one is
   missing. Trim a quote with an ellipsis rather than tidy its grammar. It checks nothing
   outside quotation marks: paraphrased figures need rule 12.
2. **Attribute only from the settled speaker spec.** Read the whole attributed transcript
   first; if a line reads as the wrong person, fix the spec and re-push before quoting it
   (2026-10-06: two of Anne's sentences had been duplicated under staff names).
3. **Presence and absence need evidence the post can stand on** — the chair's word, the
   minutes, or the owner. "Not heard" is not "absent"; leave it out rather than infer it.
   Remote attendance by Teams is stated when it is settled (the Teams active-speaker label,
   or the owner).
4. **Figures come from the packet or the slides, and the caveat says so.** Prefer the
   packet's exact amount when the speaker rounded ("just over $200,000"; $202,359.30 in the
   quote) and say whose number it is: a vendor's not-to-exceed is not a price.
5. **Report, don't grade.** Positions are attributed to the trustee or administrator who took
   them; the lede may say what most of the board wanted ("most trustees said it is too slow")
   only when the transcript shows it.
6. **A workshop votes on nothing.** Say which items come back to which regular meeting.
7. **No em or en dashes anywhere in the post** (the owner's preference, applied from
   2026-10-20). Use commas, colons, periods and parentheses, and plain hyphens in ranges
   and votes (`6-0`, `grades 3-5`). The first comment is the YouTube description, and
   `push_desc.py` opens it with a colon for the same reason. The script does not check
   this: run `grep -nE '—|–' facebook/<date>.md` before generating.
8. **The owner's own public comment is reported in the first person**, since the post goes
   out under his name ("I spoke, asking the board for three things: …"). Summarize what was
   said, as for any other commenter; no grading of the reply.
9. **Know what a slide's number counts.** On 2026-10-20 DiPilato said 89.7 percent of AP
   students scored a 3 or higher; the 10-06 post's 86.1 percent was a different measure. The
   slide titles say which: "Individual Students Scoring 3 or Higher" against "AP Exam Scores
   of 3 or Higher". Name the unit in the post (students, exams, graduates), and leave out a
   comparison whose two sides count different things.

10. **Blank line between blocks** (the owner's layout from the 2026-11-12 post on): an empty
    paragraph after the title, the recording line, the lede, every section title, every body
    paragraph and every list; consecutive `· ` bullets stay together. Section titles are bold on
    their own line. `facebook_notes.py` writes the empty paragraphs into the .docx.
11. **Posting from Chrome** (2026-11-13): in the group composer, paste HTML (`<p>` per block,
    `<p><br></p>` for each blank line, `<strong>`/`<em>`) with a synthetic `paste` event after a
    real click in the editor; Facebook keeps the bold, italics and empty paragraphs. Verify the
    editor's block, bold and italic counts before pressing Post.
    **Editing a live post** (2026-12-02, same editor): `document.execCommand('insertText')` ignores a
    scripted selection and appends at the end, and scripted `delete` does nothing. What works is
    selecting the phrase with a DOM `Range`, waiting a moment, then typing the replacement as real
    keystrokes (the extension's `type` action); the typed text keeps the italic of the paragraph it
    replaces. Typing a word such as "December" opens Facebook's mention list: click elsewhere in the
    text to close it before Save. Check the editor text against the source (word count and a hash of
    the whitespace-collapsed text) before Save, and again on the reloaded permalink.
12. **A figure about an earlier decision comes from that decision's document, not from a
    sentence at this meeting.** The 11-10 post said "(almost 160 aide positions were part of the
    $12 million in cuts)". Trudel had said the aides "were part of the overall $12 million in
    reductions. So you had a large number, almost 160 across this district": 158 was the
    headcount before the cuts, and the June 1 reduction list cut them to 104 (54 FTE,
    $1,334,362). Corrected in the live post on 2026-11-14. No check could catch it: the script
    checks only quoted text, this was a paraphrase, and both numbers are in the transcript.
    For each number in a draft, ask whether it is about tonight or about a past decision (cuts,
    staffing counts, votes, prior years). For a past one, find the meeting where it was decided
    in D1 (`SELECT url, substr(text, …) FROM chunks WHERE lower(text) LIKE '%…%'`) and write
    what the document says. When a sentence puts a count next to a total, settle which one the
    count measures before using it.
13. **The source file stays equal to the live post.** After any edit to the live post (a
    correction, or the owner's own wording), diff the live text against `facebook/<date>.md`
    and bring the source into line: strip `**`/`*` markers, collapse whitespace, and compare
    word by word inside the page (the extension truncates long returns). The 11-14 QA found
    one drift this way: the owner had posted the lede as "three hour and fourteen minute".
14. **A claim names its speaker when a reader could guess wrong.** A bullet without a name reads
    as the presenter's when its section opens "Dan Trudel presented…". The 11-10 restored-support
    bullet merged Machesky's figure (0:14:45) with Trudel's aide count and amendment date (0:17:05,
    0:18:45) and named neither; it now says who said what. Put a claimant's own qualifier with it
    (Machesky: the reported figure is "just under a million" until more aides are hired).
15. **"Most of the meeting" is a measurement.** The 11-17 draft opened "Most of this one hour
    regular meeting went to the 2025-26 audit"; the audit ran 0:12:58 to 0:29:19, 16 of 59
    minutes. It was the largest item, and the lede now says so. Before writing "most" or "much of"
    in a lede, take the chapter times from the description and do the subtraction.
16. **An unidentified line is not quoted, not even as "someone added."** The 11-17 draft had
    Trudel introducing Quinton Trudell ("no direct relation," someone added); the spec leaves that
    line Unidentified, so it came out. The same goes for figures only an unidentified speaker gave:
    the 11-17 "about 1.1 million dollars" from the three-year enrollment blend has no speaker
    and is not in the post.

17. **A plan is the speaker's, with the speaker's hedge.** The 11-10 post said the Troy High JV
    baseball field "comes to the Board at the December 1 workshop" and, in the caveat, that "the rest
    of the Athens bids" did too. Machesky had said "likely ... in December" and Trudel "hoping" by
    December 1; the field was not on the 12-01 agenda, and 12-01 brought eleven Athens trades with
    more due in January. Corrected in the live post on 2026-12-02. A date or next step said at the
    meeting goes in the post as that person's expectation ("Machesky said it would likely come in
    December"), not as fact, and that goes for the caveat too, which has no speaker to hide behind.

## Source syntax (`facebook/<date>.md`)

One block per line; blank lines are ignored.

| line | becomes |
|---|---|
| `*text*` | italic paragraph (title, caveat) |
| `**text**` | bold paragraph (lede, headings) |
| `Meeting Recording - URL` | italic label + plain link |
| `· text` | bullet line |
| `> text` | italic stand-alone quote |
| anything else | plain paragraph |

The script also refuses a post that does not open with title, recording line and lede, or
does not close with **One important caveat** and one italic paragraph. `--comment-file`
substitutes a text file for the D1 description (a recording that is not a board meeting).

## Reading a past post (for format questions)

The group search at `/groups/tsdytroymiupdates/search/?q=Meeting%20Recording` lists the
posts; their "Leave a comment" control opens the permalink with the comments. Through the
Chrome extension, `innerText` of the post container gives the text and its `<strong>` /
`<em>` elements give the formatting. Output containing the archive link is blocked by the
extension (it has a query string) — mask `?…` before returning it.
