# UIBT-53 New-tab menu with two tables

Status: **PASS** (R ran; Q by readback; I not run)

Files: the PATCH is in `../UIBT-52/write-52-53-54-62-64.js`; `records-readback.json`.

## Written
PATCH of `chrome_tab` (`f191a3e4198a418cba6e9b6070e5d7cd`): `newTabMenu` with two entries of the chapter shape, "New incident" (`incident`) and "New problem" (`problem`).

## Runtime
The "+" in the tab bar opens a menu with "New incident" and "New problem". "New problem" opened a tab "Create New Problem" at `/now/uibm-t50/record/problem/-1_uid_1` with the problem form and number PRB0040003.

## Deviations
None. Note: the URL of a new record is `-1_uid_<n>`, made by `multiInstField` = `sysId`.
