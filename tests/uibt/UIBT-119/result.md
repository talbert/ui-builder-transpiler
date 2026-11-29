# UIBT-119: `TRANSLATION_LITERAL` and `required_translations`

**Status: PASS.** Letters Q, R (Table API page); I, Q, R, B, S (update set page). F not run.
dev435256, UI Builder 30.1.12, 2026-11-28 about 15:55 to 16:03 Denver, batch K-backlog2, user `admin`.

## What was written (`gen_t119.py`)
Two equal pages (copies of "UIBM Gen C" without script and data): `records.json` by Table API, path `uibm-t119`; `out/uibm-t119x.xml` by update set (9 rows, preview 0 problems, committed, retrieved set `7d55c008cc7d152e04ecb0184d0cad15`), path `uibm-t119x`.
Nine headings. Eight have `label` = `{"type":"TRANSLATION_LITERAL","value":{"code":null,"comment":"","message":<text>}}`, one has a `JSON_LITERAL`.
`sys_ux_macroponent.required_translations` as sent: the messages A to G, plus one EXTRA entry "T119 extra entry that no node uses", and WITHOUT the message "T119 missing from the list".

## R: what the runtime shows (the same on both pages)
| Message as stored | Shown |
|---|---|
| `T119 A ${x} end` | `T119 A  end` |
| `T119 B {0} end` | `T119 B  end` |
| `T119 C $x end` | `T119 C $x end` |
| `T119 D ${} end` | `T119 D {} end` |
| `T119 E ${x.y} and ${z} end` | `T119 E {x.y} and  end` |
| `T119 F $${x} end` | `T119 F $ end` |
| `T119 G \${x} end` | `T119 G \ end` |
| `T119 missing from the list` (not in `required_translations` on the update set page) | shown in full |
| `JSON_LITERAL` `T119 J ${x} end` | `T119 J ${x} end` |

So a `TRANSLATION_LITERAL` message is a template. `${name}` and `{0}` are placeholders; with no value they become an empty text. `${}` and `${x.y}` are not full placeholders: only the `$` goes and the braces stay. A backslash or a second `$` does not protect the placeholder. A `JSON_LITERAL` is shown as written. No console message was seen.

## Q: `required_translations`
| Path | Stored after the write |
|---|---|
| Table API (`uibm-t119`) | A to G **and "T119 missing from the list"**; the extra entry is **gone**. The instance rebuilt the list on insert. The rule is "Extract translations from UX Macroponent" (`sys_script` on `sys_ux_macroponent`, before, insert and update). `sys_ux_screen` has the same kind of rule ("Extract translations from UX Screen"). |
| Update set commit (`uibm-t119x`) | Exactly as written: the extra entry is there, the missing one is not. The rule did not run. |

With the wrong list (update set page) the page still showed every text, also the missing one. Both lists gave the same page. (All tests ran in English; a second language was not tried.)

## B and S (page `uibm-t119x`)
- The editor opened with no repair prompt. The canvas shows the same nine texts as the runtime. The Label field of "Heading a" shows the stored text `T119 A ${x} end`.
- Save with no edit (select "Heading a", cancel the preset picker, Save). After it: `required_translations` = A to G and "T119 missing from the list"; the extra entry is gone. The messages in `composition` did not change (`${x}` is kept). "Heading a" got one more property (the selected node gets its defaults).
- So a Save in UI Builder (in fact any insert or update of the row outside an update set commit) repairs the list in both directions.

## Open points settled
| Place | Statement in the monograph | What the test showed | Settled |
|---|---|---|---|
| ch04 4.2 (value types, `TRANSLATION_LITERAL`): "The runtime does not show the text `${x}` inside a `TRANSLATION_LITERAL` message. Test UIBT-83 saw this by chance. The message seems to treat …" U-0136 | as quoted | Proven on purpose, with seven forms (table above). `{0}` is a placeholder too. To show a literal `${x}`, use a `JSON_LITERAL`. | yes |
| ch04 4.17 and 4.19 ("`required_translations` should lose 'Open incidents' ... We did not watch UI Builder remove an…") U-0197 | as quoted | Watched: an entry that no node uses is removed on a UI Builder Save and on a Table API insert, and a missing message is added. It is the before rule "Extract translations from UX Macroponent" that rebuilds the list on every insert and update. An update set commit keeps what the file says. A wrong list did not change the page in English. | yes |

## sys_ids
`ids.json`. Pages: `986206c3b2451142ff8b71d08208e68c` (`uibm-t119`), `461e09ea9c72eb8dcfbe477a28401f57` (`uibm-t119x`, saved once in UI Builder).
