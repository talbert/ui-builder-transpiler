# Prompt v1.1 rerun T3: results (2026-11-29)

dev435256, UI Builder 30.1.12, admin, about 15:03 to 15:30 Denver time. Path A: upload, preview, commit in my own tab. Path C: `npm install`, `npx now-sdk build -a pdi`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py --alias pdi`. Details in `T3/A/result.md` and `T3/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T3/A | PASS | PASS | PASS | PASS (note) | not run | not run | **PASS** | 14 rows, 0 problems, log all Info. 10 newest active incidents as cards; clicks on INC0010105 and INC0010102 open the right detail (number, short description, state). |
| T3/C | PASS | PASS | PASS | PASS (note) | not run | not run | **PASS** | 16 rows in scope, read-back clean (1 expected note). 10 cards; clicks on INC0010108 and INC0010102 open the right detail. |

v1.0 failed both runs on R and B (`repeatWith` inside `propertyValues`). v1.1 writes `repeatWith` on the node (CMP-017!) and both runs now work with no hand fix.

B note: both answers give the editor URL with the route **name** (`.../<registry>/home/<screen>`). In UI Builder 30.1.12 that does not open the page; it goes to the experience page (or stays blank). With the route **sys_id** in that place, the editor opens, with no repair prompt, the right tree and no extra group node. So B passes on the pages, and the URL form is a prompt problem.

S was not run: no change was natural. N was not run: it needs a login as a user without `itil`.

## Hand fixes
None.

## Prompt problems found

| # | Problem | Prompt section | Runs |
|---|---|---|---|
| T3-1 | **Editor URL: `<route>` must be the `sys_ux_app_route` sys_id.** The prompt writes `/now/builder/ui/edit/experience/<registry>/<route>/<screen>` with no word on what `<route>` is; both models used the route name. With the name, UI Builder goes to the experience page (`/now/builder/ui/experience/<registry>`). Also, that experience page opens fine with the registry sys_id (the prompt says the `<app config>` form stays blank). | 14.3 Editor row (line 1892), 14.4, EXP-015 | T3/A, T3/C |
| T3-2 | Path C tool paths: the answer runs `../../../../prompt/tools/...` from `project/`; that is one `..` short. Give tool commands from the repository root. | 14.2 APPLY template | T3/C |
| T3-3 | Path C read-back: the printed `now-sdk query ... > readback/x.json` commands must run in `project/` (for `npx`), but `verify_readback.py` reads `readback/` next to `records.json`. Name one folder. | 14.4 CHECKS template | T3/C |

## New platform facts seen
- UI Builder 30.1.12: `/now/builder/ui/edit/experience/<registry>/<route name>/<screen>` does not open the editor; the route part must be the `sys_ux_app_route` sys_id (the editor writes that form itself when you click a variant). This answers the open question in `T3/A/gen-notes.md` item 7 (read after the results were recorded).
- (Already in the prompt, line 2036 and UPG-025: `sys_scope` `scope=sn_ui_builder` gives the version through `now-sdk query`. Confirmed again.)
- Test harness: `upload.do?sysparm_referring_url=sys_remote_update_set_list.do` without `sysparm_target=sys_remote_update_set` is the generic upload: it says "uploaded" but makes no retrieved set and no attachment.

## Records left on the instance
T3/A: the 14 rows of `T3/A/records.json`, retrieved set `1e903dfc54d26f46535c7230cfe9a387`, local set `a80f5e228378d710d6401665eeaad335`. T3/C: app `a9ff314508cd8f38228af98fc0445bdb` (16 rows), rollback `bbbd12e68338d710d6401665eeaad39e`. No incident was changed or made. I did not change the current application or update set. My two Chrome tabs were closed.
