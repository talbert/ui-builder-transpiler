# T6 path C result (UIBM P6 Tabs, Fluent)

**Status: FAIL (R).** I PASS, Q PASS, R FAIL (no hand fix applied on this run), B not run (same JSON as T6/A, which was opened), S not run.
dev435256, admin, 2026-11-29 about 10:45 to 11:10 Denver.

## I
`npm install`, build (exit 0, no `ERROR`, no `author_elective_update`), install (exit 0). App `d64cb7fd6ffea35e0b3247c9a32c4882`, rollback context `a702612a8330d710d6401665eeaad3f2`. No "Duplicate entry" in syslog.

## Q
`verify_readback.py`: 0 errors, 0 warnings, 1 note (`sys_security_acl_role` under the `Acl()` sys_id `b766557ce1594dae8d2ef2431bf3d81b`). Clean.

## R
`/x/906694/uibm-p6/home`: tabs show and switch. Content hidden: `stylized_text_1` ("Overview text") and `heading_1` ("Active incidents: 140") are in the DOM at 0x0. The count 140 was correct at that time (139 before plus the test incident INC0010106 made a few minutes earlier by T4/C). Same cause as T6/A (Container `overrides.layout` without `version`). **R = FAIL.** The sub-page did load into the viewport inside the hidden tab.

## A/C path clash
`path` `uibm-p6` on two rows (`200e92943e46c91d8ba20c8a55b5bc79` Global, `437d51224fe11d26d45eb6d51fbaacbe` app). Both URLs work.

## sys_ids created
The 16 rows of the plan table in `answer.md` (role row under the `Acl()` id above); app `d64cb7fd6ffea35e0b3247c9a32c4882`.
