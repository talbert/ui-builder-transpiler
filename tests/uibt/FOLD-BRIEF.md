# Shared brief: fold the UIBT test results into the monograph

File edits only. No browser, no instance queries, no HTML rebuild. Project root: the repository root (the folder that holds `monograph/`)

Sources of truth (read first):
- notes/instance/uibt-corrections-2026-11-27.md (the consolidated list; section 0 applies to everyone)
- notes/instance/uibt-results-*.md and tests/uibt/<TEST-ID>/result.md for detail and exact JSON shapes
Use only facts from these files. Keep the tag [TEST] for what a test proved and [PDI] for what was only seen.

What to do in YOUR chapters (other helpers edit the other chapters at the same time; do not touch files outside your list):
1. Correct every statement that the corrections file proves wrong or too wide. Search for the wording, do not trust section numbers alone.
2. Where a statement is now confirmed by a write test, change its tag from [UNSURE], [DOC], [VID ...] or [GH] to include [TEST] and remove "[UNSURE]" and sentences like "not tested" / "nobody has tried".
3. Add the new facts at the place where a reader looks for them, with the test id in the sentence (for example "test UIBT-33"). Where a test produced a working JSON shape that the chapter lacks, add it as a short fenced code block copied from the test's result.md or records.json (keep it under about 25 lines).
4. Do not delete evidence history; replace wrong text, keep right text.

Writing rules (strict): CEFR B1 plain English. Sentences of 15 words or fewer where possible, never over 25. Active voice. One idea per sentence. No idioms. Table and field names exact, in backticks, as table.field. Same term every time. Match each file's heading numbering and markdown conventions; add sub-sections at the end of a section rather than renumbering.

At the end append ONE dated line to STATE.md (append only, with `>>`), and report: files and sections changed, and conflicts you saw but did not fix (especially in chapters outside your list).
