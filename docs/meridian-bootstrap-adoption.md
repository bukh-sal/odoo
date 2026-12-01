# Installed Meridian Bootstrap adoption

The standalone redesign is now the visual and interaction reference for the installed platform. The first installed outcome is a daily customer-to-task workflow. A workspace member can find and edit a partner, open or create permitted related work, and return to the original context. An independent app author can use the same documented patterns on a custom surface.

## Reference pinned on 29 November 2026

- Local reference `codex/installed-adoption-reference-2026-11-29` in `C:/Users/mesh/Documents/GitHub/meridian-bootstrap` points to `cdea6d48063f4af4c076d42e4fe6309609bb7dd3`. The isolated Git index captured the working source and lockfile, including the latest uncommitted prototype work. The prototype branch and staging area were left in place.
- The production build passed. Nine 1440 × 900 browser captures cover Partners, Tasks and New issue in English light, English dark and Arabic light. The browser confirmed direction and theme. The local capsule links the capture manifest and the installed generation 34 evidence.

## Shared pattern map

| Reference | Installed owner | First adoption decision |
| --- | --- | --- |
| Compact top bar and icon rail, `components/shell/top-bar.tsx` and `app-rail.tsx` | `webclient/shell` and `interface/foundation.css` | Use the shared 48 px desktop shell sizing and keep regular content density. Put expand/collapse in the existing top bar. Native contexts and app-owned `AppLayout` use the same location. Check narrow focus and keyboard recovery. |
| Page titles, breadcrumbs and actions, `components/patterns/layout.tsx` | `interface/page_header`, `breadcrumb_trail` and native `search/control_panel` | Keep the existing page and record components. Align placement with the reference while preserving action permissions and history. |
| Query toolbar, table and table footer, `components/patterns/layout.tsx` and `components/ui/table.tsx` | `search/control_panel`, `views/list` and `interface/table_pagination` | Work through native Partners with more than one page. Keep native search/domain, sort, selection and pagination semantics. Apply Bootstrap utilities and theme variables where they express the design. |
| Fields, searchable menu and dialog, `components/ui/input.tsx`, `popover.tsx` and `dialog.tsx` | Native field widgets, `interface/searchable_picker` and existing dialog/focus primitives | Keep the verified picker and draft behavior. Evaluate control geometry and labels in Partners and Workboard. Date and file inputs retain native controls. |
| Open and return, `components/patterns/record-return.ts` | Native action history, `interface/record_navigation` and app-owned composition | Prove one permitted linked partner/task journey. Keep relations and role policy in the owning apps. |

The platform’s existing Bootstrap build and OWL components own implementation. Theme values and ordinary Bootstrap utilities come first. Document custom surface rules only where Bootstrap cannot express the geometry or interaction. The prototype’s React components, mock data and client state stay in the reference repository.

## First installed slice

1. Reconcile the last qualified disposable target with Docker. If its containers and data are absent, identify an owned checkpoint and its release inputs before using fresh restoration. Use a new named project for a fresh baseline if the exact checkpoint is unavailable. Record the cohort and preserve existing targets.
2. Implement the compact shared shell first. Verify that collapsing the native and app-owned sidebars keeps the work area at the same height, the top-bar control remains available, and keyboard focus has a visible return target.
3. Exercise the native Partners directory, filters and form beside Workboard’s task entry and related record view. Capture the baseline and final English light/dark and Arabic RTL states. Include native browser 200% zoom and dirty draft confirmation.
4. Save and reopen a synthetic partner edit and linked task. Return to the originating search/page. Verify that restricted or absent contributions behave according to current access, and record lifecycle and data-custody checks for the exact app combination. Document the worked shared-component example for an app author.

Progress weights reflect four outcomes: booted baseline 20%, shared shell 20%, native and custom surface adoption 25%, installed workflow, accessibility and author verification 35%. The reference pin and pattern map are preparation. They do not pass any installed outcome. Native zoom remains open until checked in a real browser.

## Installed shell evidence

The previous Docker preview was unavailable. The new owned loopback site uses port 18758. Its empty-core bootstrap passed with eight installed core addons and zero apps. The separate Partners, Workboard and Delivery install kept all 3,752 common core files and the Python metadata identical. The exact-hash-reviewed install completed and traffic resumed at generation 2. Delivery received the two scoped read grants in the test workspace to connect partners and tasks. The other fixture workspace gained no app activation.

The browser opened native Partners and Workboard from the rail in light and dark. At 1440 × 900 the bar and rail measured 48 px, and the work area started at y=48 both expanded and collapsed. The top-bar button retained keyboard focus. At 390 × 844 opening focused the context, Escape returned focus to the button, and both controls were at least 44 px wide. There were no browser page errors. Sixty-six focused source checks passed across shell navigation, app layout, paging, native save guards and searchable pickers. The local capsule points to the exact release receipts and captures.

## Populated workflow baseline

Created a synthetic organization in native Partners, found it through the normal Name search, saved its Notes and reopened them after reload. In Workboard the dirty draft prompted for confirmation, Keep editing retained its title, and the subsequent task saved. Delivery linked the task to the organization. Both the link and the task reopened after reload. Opening the task from the organization’s Work tab and closing it returned focus to the originating task button without changing the partner URL. The same operator switched to the fixture workspace without those apps and saw neither app nor the partner. No browser page errors were recorded.

The native 200% check used Chromium tab zoom. The effective CSS width went from 1424 to 712 px, device pixel ratio doubled, and pinch scale stayed at 1. Scrolling the native collection to its footer made the page-size control fully reachable, and Enter opened it. In Create partner, Tab reached the visible Notes field, and Escape closed the clean dialog. The initial report that the footer was clipped came from focusing its control before scrolling the footer fully into view. This is a one-record native Partners check. A second page and the custom task controls still need zoom verification.

## Installed surface adoption

The generation 2 captures confirmed a 1 px divider outside the Partners toolbar and native List and Status controls in Workboard. The 12-partner fixture exercises two pages at ten rows per page. Opening a page-two record and returning preserves that page, and searching by Name narrows the same directory to the saved organization.

Core 0.2.88 uses Bootstrap `border-bottom-0` on the native table control panel. The existing table supplies the divider within the card. The reviewed core-only upgrade on the owned preview kept all app archives and all eight sampled business and access tables. Generation 3 verified the 0 px control-panel border, second-page return and Name search in light and dark.

Workboard 0.2.33 applies the shared menu to List, Stage and standalone Status. The draft keeps its dependent choice logic and native datetime input. In the installed form, Arrow keys selected choices and Enter and Escape restored focus to the correct trigger. Switching between two lists replaced the stage choices. Clearing the list returned to the standalone Open status. A saved task reopened on the selected list, and a subsequent change to In progress survived a full browser reload. The [worked example](ui-author-patterns.md#worked-example-for-dependent-task-choices) records the shared components, app-owned rules and checks an author can repeat.

## Final installed qualification

The generation 4 cohort consists of core 0.2.88, Partners 0.1.25, Workboard 0.2.33 and Delivery 0.1.15. The reference is the pinned Meridian Bootstrap commit above. Both rollout plans required retained checkpoints. The core-only upgrade preserved eight sampled business and access tables and every app archive. The separate Workboard upgrade preserved the business data, grants and memberships. Only the reviewed workspace’s policy generation advanced from 5 to 6. We reconciled the completed operation against its terminal journal and resumed dispatch without replaying it.

| Outcome | Weight | Installed acceptance |
| --- | ---: | --- |
| Booted baseline | 20% | Eight-addon empty core followed by a reviewed install of three independent apps in the selected workspace. |
| Shared shell | 20% | Native Partners and custom Workboard use the same 48 px desktop shell. Toggle and focus return pass in light and dark and at 390 px. |
| Native and custom surface adoption | 25% | Partners keeps the second page and the active Name search across record return. Workboard shares its form menu with the platform and retains the dependent choices, save flow and native date field. |
| Installed workflow, accessibility and author proof | 35% | The linked task and partner edit survive reload. Closing the related task returns focus to its originating item. The unactivated workspace has no app links and an unauthorized user cannot open either saved deep link. The final comparisons include English and Arabic in both themes, plus separate native 200% keyboard checks on multipage Partners, the create form and the Workboard menu. The worked author example identifies the shared components and app responsibilities. |

All four outcomes passed, for 100/100 weighted scope. The RTL check measured the mirrored rail, table toolbar, actual form surfaces and anchored menu. Some installed app labels and placeholders are still English, including the Workboard title placeholder whose trailing punctuation reads awkwardly in RTL. Translation coverage and a mixed-script copy pass are separate follow-up work. This qualification covers the tested local cohort and its recorded install and upgrades. The local capsule indexes the exact receipts and screenshots.
