# Workboard reuse on the Meridian core

M-03, activated 21 November 2026. The installed Partners comparison uses core 0.2.60 and Web 19.0.2.59.0. Independent Workboard 0.2.19 is the starting point. Its existing shared imports include AppLayout, PageHeader, QueryDisclosure, Icon, BreadcrumbTrail and RecordSection. Its stage rules, task data, reminder outcomes and navigation intent belong to the app.

1. Build the same core with and without the existing Workboard package. Use a fresh disposable cohort and the normal empty-core bootstrap, catalog, staging and installation path. Verify the Workboard archive and the common core inventory. Keep the installed Partners and Pages cohorts available for comparison.
2. Establish a useful task in a populated list through the installed app. At comparable CSS viewport, zoom and theme, compare the queue, status grouping, board and task reader against Meridian Tasks. Use the shared author guide to identify which parts an app author can already build directly and where a missing shared contract makes the task harder.
3. In Workboard, apply a query, switch to board, open a task with keyboard and return. Verify focus, selected list, filters and layout. Make one scoped change appropriate to the task, reopen it and verify persistence. Inspect the narrow layout and its keyboard access. Resolve consequential gaps in a coherent app or shared batch using the component that owns them.
4. Pick a shared role used by the native directory and Workboard, such as the page title or focus treatment. Demonstrate the same shared change reaches both installed consumers without a Workboard-specific override. A browser-only contrast experiment can establish the consumer relationship. Ship a style change when it improves the reference comparison. Record the common export or token, any app-side work and its reason.
5. Record paired captures, the useful workflow and an author example with the exact installed versions. Advance to the connected customer workflow when the evidence proves the reuse slice. The remaining Phase 2 visual checks and Phase 4 adoptions stay in their existing gates.

[Shared UI author guide](ui-author-patterns.md) · [Delivery order](implementation-status.md#delivery-order) · [Meridian phase exits](meridian-fidelity-plan.md#implementation-sequence-and-exit-gates)

## First installed comparison

Workboard 0.2.19 on fresh core 0.2.60 completed normal installation. The two images have 3,747 identical core files. The in-app workflow created one list and one handover task. Query and selected list persisted from List through Board, the task opened and closed by keyboard with focus returned to its card, and the task stayed In progress after reload. Read-only verification found one task at revision 2, one list and three stages.

The same temporary `--mp-ui-line` override changed the native Partners footer and Workboard card from neutral gray to the same blue. The original values were restored. At 390 × 844 CSS pixels, the board had local horizontal overflow and a keyboard focus target. The whole document fit the viewport.

At matched CSS 1280 × 720 in light theme, title x was 344 on both boards. The reference title began at y80 and the installed Workboard title at y106. The generic Workspace / list breadcrumb adds a row without offering a useful return from this screen. In the scoped list, each card repeats the list name and displays a full-width stage control. Make the board easier to scan by removing those repeated labels in that context and reducing the stage control's visual weight while retaining its labels, keyboard affordance and app-owned checks. Keep useful list identity for the global view. Judge the result on a populated list before counting this slice's visual proof. The title size difference can be judged alongside these changes using the roomier baseline.

Reconciliation, installed state, task data and visual measurements remain indexed in the private capsule. The original installation succeeded. Its wrapper's final check assumed projected installation rows contain the raw version; a separate read-only check verified one raw installation and two matching enabled workspace rows.
