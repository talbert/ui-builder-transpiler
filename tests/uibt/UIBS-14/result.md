# UIBS-14 Test values and URL parameters: result

Status: **MOSTLY SKIPPED, one new step**. Most of this case is settled by sweep S3-layout (test B1-14, `tests/uibt/B1-14/result.md`: Apply writes nothing, Save writes the screen row, Hide component test value is not stored, deleted row) and by UIBS-03 (`mandatory` false and `readOnly` true for required and optional parameters). Sweep T1-clicks, 2026-11-28 about 16:28 to 17:45 Denver, dev435256, admin, UI Builder 30.1.12, Global scope. Experience "UIBM T1 Clicks" (path `uibm-t1c`, `sys_ux_page_registry` d67cd2beb4b7142e7caa734b2fb8f14f, `sys_ux_app_config` 8fc7bc8bcfda8cb9e075d815ad6ed45b), made with the Table API as a copy of the "UIBM Gen C" rows (`tests/uibt/_experience-uibm-t1c/build-browser.js`, ids in `ids.json`). All steps below were clicks and typing in UI Builder. Rows were read with `now-sdk query -a pdi` (`_experience-uibm-t1c/snapall.py`); all reads are also in `tests/uibt/T1-snaps/`. No runtime check (check R) was run.

New step (page settings > General > URL parameters > Add > pencil):
| Typed name | Result |
|---|---|
| `my param` | The field takes the text and the URL preview shows `{my param}`. The Save bar then shows "The following fields are invalid: [Required parameters]" and Save is disabled. |
| `my_param` | Same message, Save disabled (seen once). |
| `myParam` | Valid. Save > dialog "Page parameters will be synced … You can review and save the parameters to a variant by opening it in the editor." > Continue. Written: `sys_ux_app_route.fields` = `myParam`. `sys_ux_macroponent.props` of the two variants stayed `[]`; no test value row changed. |

| Tag | Statement in the monograph | What the builder did or wrote | settled |
|---|---|---|---|
| U-0842 (F-PAR-007) | Type `my param` in the wizard. Not checked by us. | Refused at Save in page settings (not while typing). An underscore was refused too. The create-page wizard itself was not tried. | partly |
| U-0843 (F-PAR-008) | We expect the same `props` entries on each variant macroponent. | The settings Save writes the route only. The variants get the entry later, when each is opened and saved in the editor (dialog text; the later Save was not run). A variant made from a template afterwards did not get `myParam` in `props`. | partly |
| U-0840, U-0841, U-0864, U-0874, U-0875, U-0891, U-0865 | (see backlog) | Settled before by B1-14 and UIBS-03; not repeated. | skipped |
| U-0844, U-0866, U-0991 | Access controls step; preview and impersonation; page collection test values. | Not run (no access step exists in 30.1.12 per S4; impersonation is forbidden). | no |
Reads: 15-06-*, 15-07-*, 15-08-* in this folder.
