# UIBT-109: variant choice, part 2 (ties, audiences, inactive screens, no default variant, conditions)

**Status: PASS (Q, R as 4 users; I for the condition rows).** Batch N-access2, 2026-11-28.
Rows: `tests/uibt/_N-access2/writes.js` (Table API, experience "UIBM T109", path `uibm-t109`, 20 routes, deterministic sys_ids) and `tests/uibt/UIBT-142/gen_t142.py on` (8 `sys_ux_screen_condition` rows by update set).
Each variant is a copy of the Gen C page whose heading starts with a label. Head `1…` = low `sys_ux_screen.sys_id`, `e…` = high.

## R (heading shown)
| Route | Variants (all order 0 unless said) | canvas only | a | b | a+b |
|---|---|---|---|---|---|
| `tie1` | LO made first, HI | LO | LO | LO | LO |
| `tie2` | HI made first, LO | LO | LO | – | LO |
| `tie3` | LO named "…Z", HI named "…A" | LO | LO | – | LO |
| `tie4` | screen HI with macroponent id low, screen LO with macroponent id high | LO | LO | – | LO |
| `tie5` | MID, HI, LO | LO | LO | – | LO |
| `aud` | A-audience LO, B-audience HI, no default | Access Denied | AUDA-LO | AUDB-HI | **AUDA-LO** |
| `aud2` | A-audience HI, B-audience LO | Access Denied | AUDA-HI | AUDB-LO | **AUDB-LO** |
| `audmix` | A-audience LO, no audience HI | NOAUD-HI | AUDA-LO | NOAUD-HI | AUDA-LO |
| `audmix2` | A-audience HI, no audience LO | NOAUD-LO | **NOAUD-LO** | NOAUD-LO | NOAUD-LO |
| `highaud` | A-audience order 10, default order 0 | DEFAULT | **DEFAULT** | DEFAULT | DEFAULT |
| `inact` | inactive order -10, default 0 | DEFAULT | DEFAULT | – | – |
| `inact2` | one screen, inactive | "Not found" / "Page not found" | same | – | – |
| `nodef` | one screen with A-audience | Access Denied | ONLY-AUDA | Access Denied | ONLY-AUDA |
| `cond1t` / `cond1f` | order -10 with one script row (true / false), default 0 | COND-TRUE / **COND-FALSE** | same | same | – |
| `cond2tf` / `cond2ft` | order -10 with two script rows | the -10 variant | same | same | – |
| `condrole` | script `gs.hasRole('uibm_t1_a')` | the -10 variant | same | **the -10 variant** | – |
| `condaud` | order -10 with A-audience and a false script | DEFAULT | AUDA+COND-FALSE | DEFAULT | – |
`admin` got a page on `aud` and `nodef` (title "UIBM T109 aud"); the admin heading was not read.

## The rule that fits all 60 results
1. Drop inactive screens. 2. Drop screens whose audience the user is not in (a screen with no audience row fits everyone). 3. Take the lowest `sys_ux_screen.order`. 4. In a tie take the **lowest `sys_ux_screen.sys_id`**. An audience gives no priority. The name, the creation order and the macroponent sys_id do not matter.
- No screen left because of audiences: "Access Denied" ("Security constraints prevent access to requested page"). No active screen at all: "Page not found".
- `sys_ux_screen_condition` rows with a script on a top-level screen do nothing: a script that returns false does not hide the variant. The Table API refuses such rows (business rule "Disallow scripted conditions for screens": "Scripted conditions are supported only for viewports and not for top level screen variants"); an update set commit lets them in, and they are ignored.
Note: for page properties and routes the HIGHER sys_id wins (UIBT-103). For screens it is the lower one.

## Open points
| Statement in the monograph | What the test showed | settled |
|---|---|---|
| U-0075 (ch02 2.x, ch03, ch15, ch17a, ch18 18.7.9): "Which variant wins when two variants share one order and differ only by audience?" | The user's audience decides first; if the user is in both, the lower screen sys_id. | yes |
| U-0076 (ch02; ch03; ch17a; ch18): "With equal order and no condition, the screen with the lower `sys_ux_screen.sys_id` was shown. We have two samples only." | Lower sys_id in 5 of 5 routes and for every user (creation order, name, macroponent id varied). | yes |
| U-0077 / U-0129 (ch02; ch03 question 20): "The test did not use audiences. So the case of the Cafeteria app is still open." | Covered by `aud`, `aud2`, `audmix`, `audmix2`. | yes |
| U-0078 (ch02; ch03; ch17a; ch18): "Audiences, inactive variants and a deleted default variant are not tested." | Inactive screens are skipped; no default + user outside the audience = "Access Denied"; only an inactive screen = "Page not found". | yes |
| U-0080 (ch02): the second `sys_ux_screen_condition` row of "Playbook SNC" | Shape confirmed (`script`, `scripted_condition`, `is_result_memoizable`). On a top-level screen two rows, like one row, have no effect. Not tested inside a viewport, where the business rule allows them. | partly |
| U-0845 (ch17a figure "How the platform picks a variant"): "No test has proven the order of the checks." | Audience filter first, then order, then sys_id (`highaud`, `audmix2`). The `screen_condition` string of the screen (UIBT-12) was not mixed in here. | partly |
| U-0848 (ch17a F-VAR-013, condition script for a whole page) | Scripted condition rows on a top-level page variant are blocked on insert and ignored at runtime. | yes (for this instance) |
| U-0858 (ch17a): "With 'lowest first, first match wins' the two email variants would never show. … do not state a full rule from the data alone." | The rule above is tested for order, audience and ties. | partly |

## Records
Experience `71090060…` / registry `71090070c0de83b0d310d6401665eeaa`; audiences `71090090…` (A), `71090091…` (B). Per route `ri` (1 = home … 0x14 = highaud): screen type `7109<ri>00…`, route `7109<ri>10…`, macroponents `?109<ri>2<n>…`, screens `?109<ri>3<n>…`, audience links `7109<ri>4<n>…`, conditions `7109<ri>5<n>…` (all end in `c0de83b0d310d6401665eeaa`).
