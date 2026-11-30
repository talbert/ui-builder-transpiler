# T5 path C result (UIBM P5 Responsive, Fluent)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (no hand fix applied on this run), B PASS with a note, S not run.
dev435256, admin, 2026-11-29 about 10:45 to 11:10 Denver.

## I
`npm install`, `npx now-sdk build -a pdi` (exit 0, no `ERROR`, no `author_elective_update`), `npx now-sdk install -a pdi` (exit 0). App `60e4354561e5dd5f6bc84ffad7c44804`, rollback context `b902ade68330d710d6401665eeaad3af`. No "Duplicate entry" in syslog.

## Q
`verify_readback.py`: 0 errors, 0 warnings, 1 note (`sys_security_acl_role` under the `Acl()` sys_id `5c5e441ad0334d0480575a233183ccbf`). Clean.

## R
Checked in iframes in my own tab (1200 px and 375 px wide; window not resized), by `getBoundingClientRect`:
- 1200 px: three cards in one row (x 16/409/803), headings 0x0 (titles not visible).
- 375 px: cards stacked (y 68/118/168), headings 0x0.
Same cause as T5/A (Container `overrides.layout` without `version`). **R = FAIL.** No hand fix written here; the T5/A fix shows the result.

## B (unfixed row)
Editor `/now/builder/ui/edit/experience/9db5d720d9b107da941835290ea9e334/5296a1ac9b08f4e01abf028b12946ca4/a70c5bb117c0f6eba8dd113a502ccebe`: banner "Different application scope. The page is in UIBM P5 Fluent" with "Edit in original scope" (expected, FLU-032). No repair prompt. Tree: Body > Container 1 > "heading_1" > Heading 1, same for 2 and 3 (extra group nodes). Save disabled; nothing saved.

## A/C path clash
`sys_ux_page_registry.path` = `uibm-p5` on two rows (`389aa14f589ce24742702a095912bb0c` Global, `9db5d720d9b107da941835290ea9e334` app). Both URLs work at runtime. See T4/C.

## sys_ids created
The 11 rows of the plan table in `answer.md` (role row under the `Acl()` id above); app `60e4354561e5dd5f6bc84ffad7c44804`.
