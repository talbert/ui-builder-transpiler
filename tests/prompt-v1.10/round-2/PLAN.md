# Prompt v1.10, second full round (2026-12-25)

The first round (folders `../T1` to `../T14`, results in their `result.md`) found two faults of the prompt. They were fixed after a probe (`../PROBE-K30/`), together with the small problems of that round. This round checks the corrected text, again on all tests. Rules: `../PLAN.md`. Differences:

- Names "UIBM L<n>", paths `uibm-l<n>`, scopes `x_906694_uibm_l<n>`. Incidents: short description starts with "UIBM L".
- T1/C-taken gets the taken scope `x_906694_uibm_k1` (name "UIBM K1 Fluent") and path `uibm-l1t`. T1/C-nametaken gets the free scope `x_906694_uibm_l1n` and the taken name "UIBM K1 Fluent"; only its pre-flight is run.
- The small game: T13/C2 (path C, `uibm-l22`, saved scores) and T14/A2 (path A, `uibm-l23`, page About).
- T4, on one page load, with a count of incidents after each step: Save with text (+1); empty Save (0); text, close with X, open, empty Save (0); text, leave the field, come back, delete all by keys, Save (0); text, delete all by keys, Save at once (0); text, delete, other text, Save (+1, the new text); double click on Save (+1 only); reload, empty Save (0).
- The game: also six games in a row with Play again, among them a game with 0 points after a game with more, two games in a row with the same points, and X then Start. The end window must show the points of the page and of the saved row each time.
- Pages for a request that names no layout have a space of 16 px at the edges and between parts.
- The last step, alone, by impersonation: users `uibm.l10a.viewer`, `uibm.l10a.agent`, `uibm.l10c.viewer`, `uibm.l10c.agent`, `uibm.l.itil`.
