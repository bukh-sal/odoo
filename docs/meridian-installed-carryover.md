# Meridian design carryover into the installed platform

The [Bootstrap theme](meridian-bootstrap-theme.md) qualifies styles emitted by the compiler. This pass also compares what the installed applications compose with those styles. The design sources are the current Meridian Bootstrap working copy and the pinned `cdea6d48063f4af4c076d42e4fe6309609bb7dd3` reference captures. Use the current source to resolve a difference when the two disagree. The [product north star](product-platform-roadmap.md#north-star-and-starting-point) and [fidelity review protocol](meridian-fidelity-plan.md#how-fidelity-will-be-judged) apply to each installed slice.

| Slice | Weight | Installed acceptance |
| --- | ---: | --- |
| Shared foundations and native collections | 20% | Compare shell, title hierarchy, search, filter, selection, table and pagination in Partners. Prove page, search and focus return using a populated directory. Reuse native Bootstrap parts. |
| Linked records and Workboard | 25% | Compare the Partners create and record surfaces, Workboard list, board and reader. Verify moving and editing, draft guards and connected return. |
| Pages authoring | 20% | Compare library, cover, editor toolbar, inspector tabs, sharing and history. Verify a saved edit, revision and viewer access in an installed workspace. |
| Documents file browsing | 20% | Compare folder path and contents, selection, context menu and preview. Exercise keyboard, file operations and return on existing file data. |
| Shell, settings and final consistency | 15% | Compare shared navigation, account, themes, panels and installed settings. Review all available apps in light, dark, RTL and narrow layouts. Capture exceptions and update the author guide. |

Start with the generation 7 comparison. The installed directory has a taller heading-to-table gap, a wider idle search and spaced-out pager buttons. Workboard still presents permanent stage selects and empty dates in its rows. These are layout and interaction differences that need changes at the point of use. Qualify app-specific changes separately so their data and permissions can be checked at the correct boundary.

The balances, inbox items and permissions shown in the reference depend on the owning installed apps. Accounting and Chat have standalone designs and no owning module in this preview. Their shared design requirements belong in the audit. Keep business app rollout inside the existing R1 boundaries.


## Shared collection qualification

The populated Partners directory used 12 records and 10 rows per page. The Bootstrap pager is centered and its footer is 49 px tall. Search occupies 352 px before filters or facets need the extra space. The update leaves the default native controls and domain logic in place.

Generation 8 preserved all eight sampled business and access tables. Browser testing then found that the active page became keyboard-focusable only after Owl patched the DOM. The generation 9 fix restores focus at that point if the user is still on the paging control. The installed browser passed keyboard paging, opening a record on page two, returning to page two, filtering by name, and reopening and returning to the same search in light and dark. The resumed urgent lane was ready. [Initial source build](evidence/G7/20261129-meridian-collection-carryover-01/candidate-build.json)

## Workboard and linked records

Workboard 0.2.34 groups List and Board beside New task, uses the same shared stage and assignee menus in both views, and reserves quiet metadata for the cards. The highest-priority fields remain in their original record. The board keeps columns 320 px wide at a 1440 px viewport. At 390 px the board scrolls within 314 px of available width and the document itself fits.

The installed save case changed a task to To do, waited for the new status and focus return, reloaded, and restored In progress. A first test reloaded before the write completed. The next read observed the already-persisted result; the test reconciled it before another write. The dark and Arabic modes verified keyboard menu dismissal and horizontal containment. Partners reopened its retained task link and returned keyboard focus to the original row. The unactivated workspace remained denied. Seven sampled business and access tables were unchanged through generation 10, with the expected single workspace policy increment. [Workboard build](evidence/G7/20261129-meridian-workboard-carryover-02/candidate-build.json)

## Pages and Documents installation

Generation 11 installed Pages 0.1.34 and Documents 0.1.17 in the existing owned workspace. The image retains the exact Partners, Workboard and Delivery artifacts. The first image included Taskfiles, which was outside the selected target. The corrected five-app composition excluded it. The installer admitted the existing parent app capability requests for Pages only in the chosen workspace and preserved previous data and grants. Documents' historical migration declaration sets the review flag even for a fresh install. The exact plan selected no migration and introduced only new app data. The independently reviewed operation completed and dispatch resumed. [Installed build](evidence/G7/20261129-meridian-writing-files-carryover-02/candidate-build.json)

Pages reuses the approved Meridian photo gallery, with the seven previous colors still valid for saved pages. Core RecordTabs supplies the selected underline and keyboard navigation for Page tools. The sharing dialog places the editable defaults and people first and folds access policy information. Documents retains its flat installed library and immutable versions and adopts Bootstrap's table and hover treatment. Arrow keys and Home/End move between file rows, and Escape returns from the detail panel to the opener. The first installed browser comparison identified a long stack of full-width Page info actions and separated file management buttons. Generation 13 moves these to named menus and uses an on-demand Pages inspector.

### Installed browser qualification

Pages created and reopened a handbook with a photo cover, saved text and a new revision. The author used keyboard tab navigation and history. In both schemes, a clean Share closed on backdrop click and a changed Share required a discard choice. An Arabic reader reopened the same saved text without edit controls. The disposable reader role was restored after the checks.

Documents accepted two actual text files, opened verified bytes and downloaded the expected filename and bytes. Keyboard navigation moved through the table, Enter opened the file, Escape restored row focus and a filename search retained the expected result. Both schemes passed outside dismissal of File actions. The generation 13 release preserved sampled page, file version, work, partner, membership and grant data. [Refinement build](evidence/G7/20261129-meridian-editor-explorer-refinement-01/candidate-build.json)

## Shell and final qualification

Core 0.2.98 is running at generation 14 of the owned disposable preview. The top bar remains 48 px. The Etamid wordmark uses 110 px in both themes on desktop. The small symbol remains available on compact screens. The browser switched to Arabic and to English from the top bar, retained the active route and confirmed RTL geometry. The appearance action reused the standard draft and reload guard. Sidebar dragging and keyboard ordering persisted through reload. Opening and closing app navigation kept the Partners title at the same vertical position. The final release maintained ten sampled business and access tables unchanged and the urgent worker returned to ready. [Final source build](evidence/G7/20261129-meridian-shell-brand-fit-01/candidate-build.json)

The final browser matrix passed Partners and Workboard fields and picker geometry at desktop width in English and Arabic, in both schemes. The clean Partners dialog closed on backdrop click. A Workboard draft retained its contents through the confirmation prompt. Native Chromium 200% reached page two by keyboard, kept the pager and Notes field in view, and opened and closed a task menu with focus return. The 390 px checks covered the stage board and Arabic shell.

The Pages editor opened the slash menu, scrolled to a keyboard-focused choice beyond the first viewport and returned to writing on Escape. A checked list item and a styled three-row table were saved and reopened in both schemes. The 15 px checkbox was within 3 px of the text center and the table rows measured about 41 px. The focused source suites passed 71 JavaScript and nine Python checks.

All five planned installed outcomes passed, 100% of the planned installed weight. Private replay notes and before/after captures are in `.local/qualification/meridian-collection-carryover-01/`, `.local/qualification/meridian-workboard-carryover-01/` and `.local/qualification/meridian-writing-files-carryover-01/`. The generation 14 images use the corrected wordmark. Editor and file sharing captures from generation 13 preserve the exact app revision comparison.

## Product coverage boundaries

The installed Partners directory has person and organization records. It has no accounting balances or CRM stages from the concept. Workboard uses its installed lists and stages. The Documents library supports files, immutable versions and Trash. Storage folders, drag-to-move, and bulk file operations need their own record and authorization contracts. Pages supports its existing revision and sharing policy. The richer role administration design, grouped notification inbox, Chat and Accounting remain prototype coverage with no equivalent app in this five-app composition.
