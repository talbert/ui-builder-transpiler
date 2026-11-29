# UIBT-139 EVAM cards: order and template keys

Status: **PASS in part** (Q, R ran). The non-admin part: needs a second user, not run.

Run: 2026-11-28, about 16:40 to 17:20 Denver time. dev435256, user admin, Global scope, UI Builder 30.1.12. Writes by Table API from a classic page tab. Checks I (update set XML) and F (Fluent) not run. No impersonation: every part that needs a non-admin user is "needs a second user, not run".
Files: `notes-raw.md` (every body value sent and every observation, in run order), `records-readback.json` (the rows as stored, read with `now-sdk query -a pdi`; several JSON objects one after another).
EVAM is the Entity View Action Mapper: it maps records to cards. Rows of test UIBT-65 were changed (they carry the prefix UIBM).

## Results
- `sys_ux_composite_datasource.sort_by` = `sys_updated_on` (definition `sort_order` = `descend`): the six cards are the six records updated last, newest first (INC0007001, 0000016, 0000003, 0000002, 0000015, 0000050). Checked against a Table API read of the 17 matching incidents.
- `sort_by` = `number`: INC0009005, 0007001, 0000055, 0000054, 0000053, 0000052 (number, descending).
- `sort_by` empty: **no cards**. The Data set shows its empty state ("UIBM T65 no cards", "Contact your ServiceNow administrator for more information."). No console error. Set back to `sys_updated_on`.
- Template `mappings.cardLabel`: it sets the `aria-label` of the card (`now-card`). With `cardLabel` = `number` the label is "INC0007001". With no `cardLabel` the label falls back to the title text.
- Template `staticValues.buttonLabel` = `{translatable:true, key:"UIBM T139 Open"}`: stored; no element and no attribute shows the text. The cards have no button (no action mapping).
- Final template: `cardLabel` = `short_description` and the static `buttonLabel`.

## Open points
| Statement in the monograph | What the test showed | Settled |
|---|---|---|
| ch05 5.13 (test UIBT-65) and ch18 18.12: no update set import, only admin, order of the cards not checked | Order checked: `sort_by` with the `sort_order` of the definition. An empty `sort_by` gives no cards. Import and second user not run | partly |
| ch05 5.13.6: a generator should add `cardLabel` and `buttonLabel` to `mappings` or `staticValues` | `cardLabel` in `mappings` works and is the accessible name of the card. `buttonLabel` is accepted in `staticValues` but shows nowhere on a card with no action | partly |
