# UIBS-26: UI interaction builder — NOT RUN

Reason: the case needs a browser profile with no extensions; the Chrome profile of the tests has the extension "SN Utils" and no other profile is available. Also `notes/instance/interaction-builder-diagnosis-2026-11-28.md` already found the cause of the empty canvas: the Diagram Builder data rows that the builder needs (`sn_diagram_builder_instance` `9e5cf921436352109d3da2e285b8f22c` and 11 more ids) are missing on dev435256, so the extension is not the cause.
Open points left open (4): U-0348, U-0349, U-0398, U-0426. Settled: no in this sweep (U-0348 and U-0349 are answered in part by the diagnosis note).
Seen in passing: the UI Builder home has "UI interactions" in the More menu and "UI interaction" in the Create menu.
