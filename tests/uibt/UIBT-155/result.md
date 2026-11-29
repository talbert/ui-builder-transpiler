# UIBT-155: custom component CLI, manifest keys and deploy cases

Status: **PARTIAL**. Letters: Q (rows read after every deploy), R (run time on `/now/uibm-t155/home`), B (UI Builder opened, nothing saved), N (20 negative manifests). I, S, F not run.
Full result, the key table and the list of settled statements: `notes/instance/uibt-results-X4-components.md` (sections 2 to 4, 6, 7).

## Variants (folder `variants/<n>/`: `now-ui.json`, `deploy.log`, `start_utc.txt`, `rows/`)

| n | Project, profile, options | What it tests | Outcome |
|---|---|---|---|
| 01 | uibm-ka, admin | rich manifest with an action that uses `action` in place of `name` | deploy stopped: `actions[4].name is required` |
| 02 | uibm-ka, admin | the same without that action; one `defaultValue` is an array | build error `Invalid character in name: 0` |
| 03 | uibm-ka, admin | array default written as a JSON string; first deploy, makes scope `x_906694_uibm_ka` | Finished; 53 rows. The XML in this folder is from `generate-update-set --offline` of the same manifest. |
| 04 | uibm-ka, admin | property removed and renamed, action removed and renamed, slot and facet removed, label changed; no `--force` | Finished; old attr, event and facet rows stay |
| 05 | uibm-ka, admin, `--force` | the same manifest | Finished; orphans gone (not the facet row) |
| 06 | uibm-ka, admin, `--force` | `id` removed, `tileIcon` without `icon`, `scriptedConfigPolicy`, `configLayout`, `component_config` | Finished; `db_image` + attachment, new component sys_id |
| 07 | uibm-ka, admin, `--force` | no `uiBuilder` block | Finished; macroponent yes, toolbox row no |
| 08 | uibm-ka, admin, `--force --strict-validate-now-ui-json=false` | `action` key and an unknown top-level key | Finished; errors shown as warnings; event row written |
| 09-two-components | uibm-kb, admin | two components, one shared event name; also `generate-update-set` online and `--fa` | Finished; makes scope `x_906694_uibm_kb` |
| 10-same-tag-other-scope | uibm-kc, admin | tag `x-906694-uibm-kb` with scope `x_906694_uibm_kc` | 6 inserts fail with 403, "Finished deploying!"; the tag now runs the kc bundle |
| 11-admin-repair-force | uibm-ka, admin, `--force` | repair after the UIBT-156 runs | Finished; attr rows good again |
| N/N01 to N20 | uibm-ka, `generate-update-set --offline` (N09, N12, N20 also online; N09 also deploy) | bad manifests | see the logs and section 2 of the notes file |

## Deviations from the chapter (ch12)
See section 6 of the notes file (19 points). The largest: the `id` key sets the sys_id; `externalConfigSources` does nothing; a plain-string action writes nothing; an array `defaultValue` breaks the build; `generate-update-set` does not stop on schema errors; the deploy writes no slot rows but the update set file has them; two components per scope work; a same-tag project in another scope takes over the tag at run time; `configLayout` hides every property it does not list.

## Not run
`develop`, `now-cli` without `snc`, a move with the `Default` update set, `shortcuts`, lifecycle actions, slot children on a page.

## Records
Section 7 of the notes file. Page ids: `page-ids.json`.
