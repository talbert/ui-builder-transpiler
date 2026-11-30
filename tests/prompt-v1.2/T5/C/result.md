# T5 path C result (UIBM V5 Responsive, Fluent, prompt v1.2)

**Status: PASS.** I PASS, Q PASS, R PASS, B PASS, S not run, N not asked for T5.
dev435256, UI Builder 30.1.12, admin, 2026-11-29 about 19:18 to 19:27 Denver. Tester for T5 (A and C). No hand fix.

## Pre-flight (read-only, `now-sdk query -a pdi`, 19:18)
| Check | Result |
|---|---|
| UI Builder version (`sys_scope` `sn_ui_builder`) | 30.1.12 |
| Company code (`glide.appcreator.company.code`) | 906694 |
| Path free (`sys_ux_page_registry` `uibm-v5`) | 0 rows |
| Role `itil` | one row `282bf1fac6112285017366cb5f867469` |
| Scope `x_906694_uibm_v5` free | 0 rows |
| Container and Heading | 2 rows |

## I
In `T5/C/project`: `npm install` (OK, only install-script warnings), `npx now-sdk build -a pdi` ("Build completed successfully", SDK 4.14.3), `grep -n ERROR build.log` printed nothing, `dist/app/author_elective_update/` does not exist, `dist/app/update` has 12 files. `xml_to_records.py` + `check_page.py` on the build: **0 errors, 0 warnings, 0 notes, RESULT clean.**
`npx now-sdk install -a pdi` at 19:19 Denver: "Installation completed". Rollback context `c108136283bcd710d6401665eeaad355`. App `e60fd1da7c6583fc485d6dc6eba92d01`.
- `syslog` "Duplicate entry" in the last 15 minutes: 0 rows.
- `sys_metadata` in the app scope: **12 rows** (10 source rows incl. the ACL role row, plus 2 `sys_module`), as the answer said.
- Step 3 of the answer (`now-sdk auth --add`) was not needed: alias `pdi` exists.
- **I = PASS.**

## Q
- ACL `98e6ec8df9c14762a45891926c47c14d`: `x.906694.uibm-v5.*`, read, active true, admin_overrides true, advanced false, decision_type allow. Role row `83db3f544b6a4961a61710893d715ead` -> `itil` `282bf1fac6112285017366cb5f867469` (the same id the build gave, as the answer said).
- `verify_readback.py records.json readback/ --alias pdi`: **0 errors, 0 warnings, 1 note (V02: role row under the `Acl()` sys_id, bound by name to `itil`), RESULT clean.** The answer predicted this note.
- Small step problem: the tool prints the queries with `> readback/<table>.json`, but the answer says to run them from `project/` with `> ../readback/<table>.json`. I changed the output path in the printed commands (no change to any row). Not a hand fix of the output.
- **Q = PASS.**

## R
How: my own tab, `/x/906694/uibm-v5/home`, tab 1512 px wide; then an iframe 375 px wide (700 px high) of the same page inside my tab (window not resized). Measured with `getBoundingClientRect` over the shadow DOM, same method as path A.

| Width | Card | x | y | width | height | Title box |
|---|---|---|---|---|---|---|
| 1512 | One | 0 | 52 | 77.8 | 88 | 43.8 x 54 at x 17, y 69 |
| 1512 | Two | 93.8 | 52 | 76.1 | 88 | 42.1 x 54 |
| 1512 | Three | 185.9 | 52 | 92.4 | 88 | 58.4 x 54 |
| 375 (iframe) | One | 0 | 52 | 375 | 88 | 341 x 54 at y 69 |
| 375 | Two | 0 | 156 | 375 | 88 | 341 x 54 at y 173 |
| 375 | Three | 0 | 260 | 375 | 88 | 341 x 54 at y 277 |

- Wide: one row, gap 16 px, padding 16px, titles visible. Phone: one per row, full width, 88 px high, titles visible. Tab title "UIBM V5 Responsive Home | UIBM V5 Responsive". No console error.
- **Equal widths (LAY-016): no** (77.8 / 76.1 / 92.4 px), as the answer warned. Not asked by the request.
- **R = PASS.** Numbers are the same as path A, to 0.1 px.

## B
- Editor URL from the answer: `/now/builder/ui/edit/experience/f8b28c3471964116a0ae8cf4f57ce495/c5d6d04babb045d0a91b1a7433bdd13b/0ce72fc134d946dfa5bf217b08a85422`. Opened in about 20 s, no repair prompt. Tree Body > Container 1 > Heading 1, Container 2 > Heading 2, Container 3 > Heading 3; no extra group node. Canvas shows the three cards.
- **Editor banner:** "Different application scope. The page is in **UIBM V5 Fluent**." with a button "Edit in original scope". Save disabled, "Add content" and "Add data resource" greyed out. I did not press "Edit in original scope" (it would change the session's current application) and did not Save.
- **B = PASS.**

## S
Not run (no natural change; a Save needs "Edit in original scope", which changes the session's application).

## N
Not asked for T5. Access checks need impersonation; kept for the final step.

## The answer's untested guesses and how they came out
| Guess | Result |
|---|---|
| Content-width cards, not equal widths (LAY-016) | Right. |
| Phone: full width, one per row | Right (375 x 88). |
| 12 `sys_metadata` rows (10 + 2 `sys_module`) | Right. |
| `Acl()` binds `itil` by name; build gave role row `83db3f54...` | Right: same sys_id on the instance; V02 note only. |
| Container `overrides.layout.version` "3.1.0" | Works. |
| Editor banner says the page is in another scope; Save needs "Edit in original scope" | Right. |

## Hand fixes
None.

## Prompt problems found
| # | Problem | Section |
|---|---|---|
| 1 | Read-back step: the tool prints `> readback/...` but the answer runs it from `project/`; the redirect path must be `../readback/...`. The answer told the user to change it, but `verify_readback.py` could print the right path itself (a `--from` or `--outdir` option). Small friction, not a fail. | 14.3, tools |

## Session state
Current application and update set not changed (Global / Default [Global] in the banner after the run). My tab was closed.

## Records left on the instance
App "UIBM V5 Fluent" `e60fd1da7c6583fc485d6dc6eba92d01` (12 rows), rollback context `c108136283bcd710d6401665eeaad355`. No incident read or changed. Added in this folder: `readback/`, `project/install.log`, new `project/build.log` and `project/built.json`.
