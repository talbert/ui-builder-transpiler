# Shared brief for the interactive UI Builder sweeps (2026-11-28)

First read tests/uibt/BRIEF.md. Everything there holds, with these changes:
- These tests are INTERACTIVE: you do the work in the UI Builder editor with clicks, as a user would, then you
  Save, and then you read the rows the builder wrote (now-sdk query with `-a pdi`, or fetch from a classic tab).
  The point is to learn what UI Builder 30.1.12 itself writes. Do not write page content by the Table API,
  except to create your empty starting experience.
- Starting experience: make your own with the Table API by copying the rows of the working experience
  "UIBM T-B Editor 1" route `t20` pattern or "UIBM Gen C" (see notes/instance/uibt-results-B-editor1.md), with
  the name and path given in your task. Or create it in UI Builder with Create > Experience (Global scope,
  Workspace App Shell); both are fine. Record which.
- Editor URL: /now/builder/ui/edit/experience/<sys_ux_page_registry sys_id>/<sys_ux_app_route sys_id>/<sys_ux_screen sys_id>
- Several helpers use the same Chrome window at the same time, each in its own tabs. Prefer element references
  (find / read_page refs) over screen coordinates; take a fresh screenshot before any coordinate click; never
  resize the window. If a click lands wrong, undo (the editor has Undo) and retry by reference.
- Save often. After each Save, read `sys_ux_macroponent` (composition, layout, data, state_properties,
  internal_event_mappings, props, bundles, required_translations, ext_controller_dep, dispatched_events,
  handled_events) for your page and diff against the previous read. Keep every read as a JSON file.
- Work to a time budget: if one item does not work after about 5 minutes, note it and go on. Report coverage
  honestly (done / skipped / failed, with counts).

Write per test: tests/uibt/<B1-ID>/result.md plus the JSON files; and one summary
notes/instance/sweep-results-<your name>.md with: coverage, the catalogue tables (the main product), statements of
the monograph the results prove wrong or confirm (with section numbers; the editor feature catalogue is
monograph/ch17b-features-editor.md, section 17b.24 lists the open points), and all records created.
Do NOT edit files in monograph/.
