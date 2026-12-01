# WebClient replacement concept

22 November 2026. The reference should explain how to operate a configurable business workspace across native views and independent apps. It should give both app authors and core renderer authors a common visual language and interaction model. The existing Meridian desktop qualification is the starting evidence.

## Styling direction after owner review

Keep the existing global app rail and the app's control of its workspace. The platform offers a sidebar pattern, styling and collapse behavior for apps that need it. The owner identified the earlier samples as visually bulky. The next decision is about styling on that existing layout.

The revised [styling study](../.local/design/webclient-style-02/index.html) keeps the 56 px global rail and 264 px contextual sidebar at the checked desktop width. One palette system serves both light and dark. The directory uses horizontal rules instead of a framed table, fewer repeated marks, and quieter secondary controls. The primary action, active navigation, text fields and focus still have clear visual cues. Color and weight communicate hierarchy independently of row spacing.

[Light directory](../.local/design/webclient-style-02/light-directory.jpg) · [Dark directory](../.local/design/webclient-style-02/dark-directory.jpg) · [Light form](../.local/design/webclient-style-02/light-form.jpg) · [Dark form](../.local/design/webclient-style-02/dark-form.jpg)

The in-app browser showed matching shell columns in both themes and retained the open form while changing appearance. Sample field boundaries measured 3.83:1 in light and 4.48:1 in dark against the field fill. This is a prototype measurement. The next visual gate is a denser table and the same palette across focus, selected, disabled and validation states before proposing shared styles for the installed product. [Measured token pairs](../.local/design/webclient-style-02/contrast.json)

## Recommendation

The first comparison explored **Workbench** as a roomier default and **Console** for jobs that repeatedly compare rows. It informed the revised styling study above. Keep navigation, focus, action order and terminology consistent when density varies by task.

| Direction | Design choice | Tradeoff |
| --- | --- | --- |
| A. Workbench | Soft neutral surfaces, restrained green accent, wider contextual navigation and 44 px table rows. | The default gives record identity and content more space. Wide transactions need an explicit wider layout. |
| B. Console | Cool surfaces, blue accent, narrower navigation and 38 px rows. | More rows and columns fit. Long sidebar labels and forms with inline errors need more room. |

The [interactive concept board](../.local/design/webclient-directions-01/index.html) uses the same records and scenes for both directions. It is a standalone local HTML file with synthetic data and simulated form submission. Directory search, switching between complete design directions, and opening and returning from the record editor were checked in the in-app browser. The examples show a narrow slice of business work and do not establish an installed design system. [Workbench directory](../.local/design/webclient-directions-01/workbench.jpg) · [Console directory](../.local/design/webclient-directions-01/console.jpg) · [Workbench record](../.local/design/webclient-directions-01/workbench-record.jpg) · [Console record](../.local/design/webclient-directions-01/console-record.jpg)

## What to carry over

| Local reference | Carry forward | Improve or test |
| --- | --- | --- |
| Meridian `dsf_exp_01` | Recognizable rail, app-owned context sidebar, light popovers, compact forms, informational readers and familiar landmarks between apps. | Consolidate shell search and app switching. Keep keyboard shortcuts discoverable on demand. Validate borders, focus and long options on real surfaces. The prototype's own critique identifies how extra entry points accumulated. |
| Bootstrap / Folio | Clearly distinct page, section and record hierarchy. Semantic controls and a token layer that themes those controls consistently. | Use the architecture as a reference for ownership. Keep Bootstrap class names as implementation details where native renderer behavior already owns them. |
| Bootstrap Fluent reference | Clear business commands, form grouping based on decisions, predictable row comparison and task-specific operational screens. | Move command density behind task context. Prefer one primary command and show bulk operations when records are selected. |
| Bootstrap Fumadocs reference | Neutral type and surfaces, restrained reading width, focusable wide table overflow, useful column preferences. | Keep roomy reading for records and documentation. Add enough control contrast and density for high-volume operations. |
| Fuma multiapp | Platform shell owns app switching and workspace context. Each app owns its navigation, record actions and the useful shape of its own workspace. Context returns with the user. | Offer a sidebar, wide work area or reading layout as app choices. Verify navigation back to the original work in a real cross-app sequence. |

Outside references support specific design decisions:

- Give collection pages a stable place for search, filters, display options and selection. Bring bulk operations forward only when a selection makes them relevant. Keep applied criteria visible and distinguish filtering the dataset from changing its appearance. [Carbon data table](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines), [Linear display options](https://linear.app/docs/display-options)
- Offer list-to-detail as the ordinary path. Try a split view for repeated record review where keeping the queue visible saves work. Use a full-width editor when a task needs line items or substantial related actions. [SAP Fiori flexible column layout](https://www.sap.com/design-system/fiori-design-web/v1-154/page-types/page-layouts/flexible-column-layout)
- Give common actions visible labels. Group infrequent contextual commands in a consistent menu and support focus return. A searchable choice owns selection semantics and the text caret. An editable grid is justified by actual spreadsheet-like work and has a separate keyboard model. [Primer action menu](https://primer.github.io/design/components/action-menu/), [W3C combobox and grid patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)

## Odoo capabilities the replacement should preserve

| Capability | Placement in the new WebClient |
| --- | --- |
| Search by field or related value, saved views, grouped records, advanced match rules and archived scope | One collection query row. Applied filters stay visible. Keep common presets one step away and expose **Advanced filters** for nested rules. Let app authors curate the fields offered on ordinary business views. [Odoo search, filter, and group records](https://www.odoo.com/documentation/19.0/applications/general/search.html) |
| Optional columns, selection, pagination and deliberate inline or batch editing | Column controls in **Display**, scoped batch actions after selection, pagination below the table and explicit cell-edit mode only where the work needs it. Verify selection across pages and save feedback independently. |
| Activities, related records, notes and history | A readable record with the next follow-up visible, meaningful links to related work, and Activity deeper in the page or a focused panel. Use clear labels for internal notes and external messages. Honor whatever optional apps and user access contribute. [Odoo activities](https://www.odoo.com/documentation/19.0/applications/essentials/activities.html), [Odoo chatter](https://www.odoo.com/documentation/19.0/applications/productivity/discuss/chatter.html) |
| Choice of native view, dialogs, forms and relation pickers | Keep author choice. A small addition can use a modal, a contextual draft can use a side panel, and a transaction can use a page. Shared components cover focus, validation, loading, save and draft dismissal. |

## Next design pass after direction selection

Design three connected scenes before changing the product WebClient:

1. **A realistic directory and record.** Find a customer via a saved view or advanced filter, open the informational reader, schedule a follow-up, and return with query, scroll and focus intact. Compare a populated customer with a sparse one. There should be an understandable next action in both.
2. **A dense transaction.** Draft a quote or order with several line items, fix an invalid value, inspect the related customer, and return to the draft. Compare 44 px and 38 px row density on a genuinely populated grid. Preserve units, money alignment, dirty-draft feedback and ordinary keyboard entry.
3. **An independent app using the same language.** Exercise a searchable choice and small creation flow in Workboard, with an app-owned layout. Write down what it needed from the shared layer and why any additional author hook is justified.

Judge the reference by whether a newcomer can find the main action, explain the active scope, tell saved from unsaved, and return to their place. Check whether repeated work stays readable and efficient at desktop width and whether keyboard focus and validation remain clear. Choose the tokens and component states after these scenes hold up. Then map native WebClient renderers and app-facing primitives onto the chosen design in bounded installed slices. Legacy widget retirement needs an observed equivalent workflow and checks for behavior, current access and durable data.

## Rail and table comparison

The compact study is a local prototype at `.local/design/meridian-compact-03/index.html`. The rail and table switches are independent. The same directory and surrounding shell are used in each comparison. Browser captures include the previous light view, the rail-only light view, and the combined light and dark views. This is design evidence for review.

Meridian's global rail uses a 56 px track, 44 px targets with 4 px gaps, 19 px app glyphs, and a neutral selected fill with a 2 × 20 px indicator. The previous study used 35 px targets and 17 px glyphs with a blue selected tile. The new study separates app identity from active state. Color identifies the app and a neutral fill and marker identify the current app. The existing shadows are retained.

Meridian's rendered Partners directory uses 40 px body rows with 13 px text, a 36 px header with 11 px text, and 32 px query controls. The prototype tries that density and reduces the emphasis on secondary cells while retaining readable names and aligned figures. Five illustrative rows show the visual change. They do not exercise native table behavior.

The first table implementation plan should compare the installed native Partners directory with a populated transaction or independent-app list. Check sparse, dense, and horizontally crowded tables, with real search, sorting, selection, filtering, pagination below the table, and return from an opened record. Include editable line items in the second view where applicable. Keep names scannable and currency aligned. Use shared table primitives where the workflows agree, and record which features need a separate state or renderer. Compare light and dark at desktop width before choosing shared defaults.
