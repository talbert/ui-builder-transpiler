# Prompt v1.5 rerun T9 (theme for one experience): results (2026-11-30)

dev435256, UI Builder 30.1.12, admin. Tester run about 10:10 to 10:16 Denver. Path A: upload, Preview, Commit. Path C: `npm install`, `npx now-sdk build`, `npx now-sdk install -a pdi`. Q by `prompt/tools/verify_readback.py`. Details in `T9/A/result.md` and `T9/C/result.md`.

## Summary

| Run | I | Q | R | B | S | N | Status | One line |
|---|---|---|---|---|---|---|---|---|
| T9/A | PASS | PASS | PASS | PASS (note) | not run | PASS (theme) | **PASS** | 12 rows commit clean, 0 preview problems; button `rgb(0, 121, 107)`, page header `rgb(38, 50, 56)` at `/now/uibm-y9/home`; shell still Coral. |
| T9/C | PASS | PASS | PASS | PASS | not run | PASS (theme) | **PASS** | 14 rows install clean; same colours at `/x/906694/uibm-y9/home`; shell still Coral. |

B note (A): the linter shows "Buttons need at least one event to work"; the answer chose a button with no handler (the request does not say what it does). Same on C.
N: only the "theme stays off the shell" part. Access as non-admin users is left to the final N step (testers do not impersonate).

## Compared with v1.0 to v1.4

| Run | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | v1.5 | Against v1.0 | Against v1.1 to v1.4 |
|---|---|---|---|---|---|---|---|---|
| T9/A | FAIL (R): header stayed white, wrong CSS variable | PASS | PASS | PASS | PASS | PASS | better | same |
| T9/C | FAIL (R): same cause | PASS | PASS | PASS | PASS | PASS | better | same |

No regression. The answers have the same shape as in v1.3 and v1.4 (Portal App Shell, empty `parent_app`, two theme keys, primary button). Small improvement over v1.4: the path A editor opened on the first load (v1.4 needed three loads; that was shared load, not the rows).

## R details (computed styles over the shadow DOM)
| Run | URL | Button background | `.sn-canvas-header-container` (1512 x 56) | Root `--now-color--primary-1` |
|---|---|---|---|---|
| T9/A | `/now/uibm-y9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |
| T9/C | `/x/906694/uibm-y9/home` | `rgb(0, 121, 107)` | `rgb(38, 50, 56)` | `0, 121, 107` |

## Platform shell theme (Coral) before and after
| When (Denver) | `m2m_app_theme` for Unified Navigation `c86a62e2…` | `/now/nav/ui/home`: `--now-color--primary-1` / `--now-unified-nav_header--background-color` |
|---|---|---|
| Before, 10:10 | Coral `fad87d2c…` order 0, Polaris `31bf91ae…` order 1 | `0,128,163` / `3,45,66` |
| After A commit, about 10:13 | (not read) | `0,128,163` / `3,45,66` |
| After C install, 10:15 to 10:16 | same 2 rows | `0,128,163` / `3,45,66` |

## Hand fixes
None.

## Prompt problems found
None. Saved command files hold the real alias `pdi`; no `<alias>` literal in any file.

Read after the results were recorded: both `gen-notes.md` files report that the prompt has no ask-first question for the `now-sdk` alias, but CHK-017 needs one (Section 14 intro, CHK-017, 15.1.1). Both answers took `pdi`, which is right for this tester. Path A notes also say path A G1 has no Appendix A template (Section 4 table, 4.9, A.9, A.10), and `check_update_set.py` prints only note counts. The tests did not hit these problems. `project/README.md` (template text) says `-a <alias>` as a general rule; it is not a saved command file.

## New platform facts
None proved.

## Records left on the instance
T9/A: 12 Global rows, retrieved set `eecbea16e596daf321ed30e5118757eb`, local set `a4742ef283bc5b10d6401665eeaad3a5`. T9/C: app "UIBM Y9 Fluent" `0a35ed6b5ffacc368e36902616e5a37a` (14 rows), rollback context `71e4e6f683bc5b10d6401665eeaad3aa`. No incident changed. The session's current application and update set were not changed. My Chrome tab was closed. `node_modules` under my runs deleted.
