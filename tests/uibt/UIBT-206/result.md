# UIBT-206: variant choice, part 3 (condition, audience and tie in one collection; conditions in a viewport)

**Status: PASS** (Q by HTTP 201, R as 3 users). The viewport part gave a negative result. Batch X1-access3, 2026-11-28. Rows: `tests/uibt/_X1-access3/writes.js` (experience "UIBM T206", path `uibm-t206`, registry `72060070c0de83b0d310d6401665eeaa`). Every top-level route has the required field `kind`; the condition is `kind=x` in `sys_ux_screen.screen_condition`. URL `/now/uibm-t206/<route>/x` (fits) or `/y` (does not fit). LO / HI = low / high `sys_ux_screen.sys_id`. Audience A = role `uibm_t1_a`, B = `uibm_t1_b`.

## R: heading shown
| Route | Variants | `canvas` (in no audience) | `a` | `ab` |
|---|---|---|---|---|
| `five/x` | F1 cond + A, order 5, HI; F2 cond, order 10, LO; F3 B, order -10; F4 plain, 0, LO; F5 plain, 0, HI | F2 | **F1** | **F1** (not F3 at -10) |
| `five/y` | same, condition does not fit | F4 | F4 | – |
| `m1/x` | cond order 10; plain order -10 | cond | cond | – |
| `m2/x` | cond + A, order 0, HI; plain, order 0, LO | plain | **cond** | cond |
| `m3/x` | cond, 0, HI; A plain, -10, LO | cond | **cond** | cond |
| `m4/x` | cond HI; cond LO (equal order) | LO | LO | – |
| `m5/x` | cond `kind=y`, -10; default 0 | default | default | – |
| `m6/x` | cond order 10 LO; cond order 5 HI | order 5 | order 5 | – |
| `m7/x` | cond + A, 10, LO; cond + B, 10, HI; default | default | A | **A (LO)** |
| `m7/y` | same | default | default | – |
| `m8/x` | cond + A, order 10; B plain, order -10; default 0 | default | cond | **cond** |
| `m9/x` | only cond + A | Access Denied | page | page |
| `m9/y` | same | Access Denied | **"Not found" / "Page not found"** | – |

## The rule that fits all results
1. Drop inactive screens. 2. Drop screens whose audience the user is not in. If none is left: "Access Denied". 3. Of the rest, screens whose `screen_condition` fits the route parameters come first; screens with a condition that does not fit are dropped; screens with no condition come after all fitting ones. If only non-fitting ones are left: "Page not found". 4. Inside the group take the lowest `order`. 5. In a tie the lowest `sys_ux_screen.sys_id`.
The audience step is done by the server: the HTML document lists only the screens that are left for this user.

## Viewport (`/now/uibm-t206/vp/sub/<route>`; parent page copied from UIBT-12; child routes have `parent_macroponent` = the parent page and element id `viewport_1`)
The Table API accepted all 13 `sys_ux_screen_condition` rows (the business rule lets them in for a viewport route).
| Route | Variant at order -10 (unless said) with script rows; default at 0 | `canvas` | `a` |
|---|---|---|---|
| `c1` true | | variant | variant |
| `c2` false | | **variant** | variant |
| `c3` true + false, `c4` false + true, `c5` true + true | | variant | variant |
| `c6` `gs.hasRole('uibm_t1_a')` | | **variant** | variant |
| `c7` false, order 10 | | default | default |
| `c8` true, order 10 | | **default** | default |
| `c9` false, no default | | variant | variant |
| `ca` audience A + true | | default | variant |
So the script rows changed nothing: false did not hide, true gave no rank, and the join of two rows cannot be seen. Only `order` and the audience decided. The document names the chosen variant with `"applicable":true,"condition":""` and the route has `"hasRouteConditionScript":false`. Limit: the nested page was opened by URL only, not by a viewport handler, tabs or `conditions_params_mapping`.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| V-0006 (ch00-front, ten findings): rule without `screen_condition` | Rule above, with the condition step between audience and order. | yes |
| V-0078 (ch02 2.11.4): "Test UIBT-109 did not mix the two." | Mixed in 10 routes; a fitting condition ranks above `order` and above an audience variant with a lower order; the audience filter comes first. | yes |
| V-0079 (ch02 2.14.6, 2.20): how two `sys_ux_screen_condition` rows of one screen are joined | Inside a viewport opened by URL neither one row nor two rows had an effect, so the join stays unknown. | partly |
| V-0596 (ch15 15.6.8): "The test did not try a condition inside a viewport" | Tried: rows are accepted, no runtime effect by URL. | partly |
| V-0794 (ch17a 8 Variants): the rule | Extended as above. | yes |
| V-0795 (ch17a F-VAR-013) | Scripted rows had no effect on a top-level screen (UIBT-109) nor in a viewport by URL. | partly |
| V-0801 (ch17a 8.1) | Order, audience, tie and condition are now tested together. | yes |
| V-0959 (ch18 18.6.2): two live variants with order 0, user with both roles | Lower `sys_ux_screen.sys_id` (`m7`, and UIBT-109). | yes |
| V-0970 (ch18 18.7.9): "The test did not mix in `sys_ux_screen.screen_condition`." | Mixed; see the rule. | yes |
| V-1029 (ch18 18.12 q77) | Second half yes (mix rule). First half: no effect by URL; other ways to load a viewport not tested. | partly |

## Records
See the batch file. Per route `ri` (1 = home, 2 = five, 3–0xb = m1–m9, 0xc = vp, 0xd–0x17 = c0–ca): screen type `7206<ri>00…`, route `7206<ri>10…`, macroponents `?206<ri>2<n>…`, screens `?206<ri>3<n>…`, audience links `7206<ri>4<n>…`, conditions `7206<ri>5<n>…`.
