# B1-14 Test values (sweep S3-layout, 2026-11-28, UI Builder 30.1.12, dev435256)

Status: DONE for URL parameters and the missing row. The Hide component test value is NOT stored on the server (finding).
Page: "UIBM S10 b14 Test values", `/now/uibm-s10/b14/{word}` (required parameter `word`, made with the Table API as part of the empty start page).
`sys_ux_macroponent` 9f9541db3836dcd32cfd6033ad870655, `sys_ux_screen` 023d3737300464f3fc5dbdc4142a4f59.

| Step | Action | Result |
|---|---|---|
| 1 | Open the page. Screen row 32be5e2886d3283e3cd6fe7678b72c8e exists with empty `macroponent_config`. | The stage shows "Missing test values for URL parameters" and the button "Edit test values". The header chip "Test values (1)" has a warning icon. Save and Preview are disabled. |
| 2 | Edit test values > `word` = alpha > Apply. | Apply is an edit: Save becomes enabled; no row changes yet. |
| 3 | Save. | Screen row (`screen` set): `macroponent_config` = `{"word":"alpha"}` (plain name and value, no typed wrapper). A second row appears with `macroponent` = the page, empty `screen`, `macroponent_config` = `{}`. |
| 4 | Add a Heading. Component visibility > Test value > "True (component is hidden)". Save. | No `sys_uib_screen_test_values` row changes (both rows keep `sys_mod_count`). The node keeps `isHidden` = `{"type":"JSON_LITERAL","value":null}`. No `sys_user_preference` row for it. After a reload the radio is back on "None". The value lives only in the open editor session. Files 01-*.json. |
| 5 | Table API DELETE of the screen row 32be5e28... (HTTP 204). Open the page again. | The editor opens with no error and no repair prompt. It shows the state of step 1 again ("Missing test values for URL parameters"). Opening does not create a row. |
| 6 | Edit test values > `word` = beta > Apply > Save. | A new screen row 60bec91a83b41710d6401665eeaad3d0 with `{"word":"beta"}`. The stage renders the heading. File 02-*.json. |

## `sys_uib_screen_test_values.macroponent_config` shape
- A flat JSON object: URL parameter name to plain value. Example from the Form bundle on b10 (written by the builder itself): `{"table":"task","sysId":"08a027f0553743102ca070799200e812"}`. The chip showed "Test values (11)", but only the two required parameters are in the row.
- The row with `macroponent` set and `screen` empty stayed `{}` in every test of this sweep (7 pages). What it holds was not found.

## Monograph
- Question 18 (section 18.12): confirmed again. The row is not needed to open the editor. New: for a page with a required parameter the editor shows an empty-state instead of the page until a test value is applied.
- 17b.24 point 3: the test value for Hide component is not written to `macroponent_config`.

Not tested: test value for an optional parameter; test values of client state parameters or data resources.
