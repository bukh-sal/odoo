# Meridian Bootstrap theme in the installed web client

The standalone reference is Meridian Bootstrap at `cdea6d48063f4af4c076d42e4fe6309609bb7dd3`. The previous [installed adoption](meridian-bootstrap-adoption.md) carried over the shell, shared interactions and app workflows. This item makes Meridian the default for Bootstrap components in the installed web client.

| Outcome | Weight | Evidence required |
| --- | ---: | --- |
| Bootstrap compilation and inheritance | 45% | Compile the reference spacing, typography, grid, palette and component settings into the existing web bundles. Compare plain Bootstrap markup before and after in the installed browser. |
| Installed native and independent app workflows | 40% | Open directories, create forms and anchored menus in English and Arabic in light and dark. Check keyboard and dismissal, mobile layout, browser zoom and a saved record after reload. |
| Release qualification and author handoff | 15% | Review the exact core release, verify app artifacts and data after the upgrade, document the theme entry points and any exceptions. |

## Implementation

`web.assets_backend` loads `meridian_bootstrap_variables.scss` before the vendored variables and `meridian_bootstrap_utilities.scss` before Bootstrap generates the utility CSS. The lazy bundle loads the same variables so deferred views use the same scale. The installed client uses its existing Bootstrap 5.3.3 build and Sass compiler. The frontend and customer report bundles keep their own compilation settings.

Use `.btn`, `.form-control`, `.form-select`, `.form-check-input`, `.dropdown-menu`, `.badge`, `.table`, `.card`, the modal and offcanvas classes, and the generated utility classes first. Use the web client's shared components when a control needs keyboard state, anchoring, dismissal, validation, responsive navigation or an app-owned layout. The web client's native `o_input` widgets and app-specific surfaces use the same palette through `--mp-ui-*`.

The theme retains the installed 14 px body base, the 34 px regular field size and stronger contrast for focus, field and outlined action borders. Meridian uses a 32 px field wrapper and 16 px base in the standalone reference, with smaller Bootstrap utilities at call sites. Its 72 px `$input-height` is unsuitable for native input groups and editor fields. Generic modals keep a 12 px viewport margin on narrow screens. Native desktop sheet and drawer geometry, table row separators, browser date and file chooser behavior, and validation indicators remain governed by the web client. Bootstrap's stock button and color helper Sass arithmetic requires literal colors. The framework emits the light and dark variants through the existing Bootstrap component variables so the generated classes can react to the native theme bundle.

The first plan for core 0.2.89 was refused because the web maintenance validator accepted only appends to the interface bundle. Core 0.2.90 admits exactly the ordered two variable-file references and the one utility directive. Both new files must have independently inventoried content digests and all remaining declarations and order must match. The staged image, recorded plan, independent reconstruction, exact-hash approval and checkpoint are required as before. The guard tests also reject unrelated edits, reordered and duplicate declarations, missing source and invalid digests.

The first installed pass showed legacy badge and dropdown rules winning over the Sass theme. The follow-up removes those duplicate overrides, sets solid and outlined contextual button colors in both schemes and binds alerts to the same roles. The Arabic light page also served an RTL stylesheet from the predecessor. Its stock asset version was based on the native descriptor and the installed core-only profile lacks `mp_shell`, which had the release-aware RTL factory. Core now binds the three stock RTL CSS URLs to the image inventory and prepares both themes and print before opening traffic. JavaScript and debug bundles still follow their native path. The browser check requires a current stylesheet URL and the compiled theme rules in the loaded document.

The final visual pass caught a dark calendar glyph against a dark field. The legacy WebClient body set `color-scheme: bright`, overriding the document's browser-native theme. The same scheme token now reaches the document and native inputs. Stock Bootstrap menu rows also use their own active state and leave native widget decoration to the native dropdown component.

## Qualification

Core 0.2.94 is live on the owned preview at port 18758, generation 7. The [candidate build](evidence/G7/20261129-meridian-bootstrap-theme-07/candidate-build.json) was applied under operation `7352a144-837a-40fb-8af4-cbf3a26f1d3b` after independent reconstruction and exact-hash review. Each installed upgrade completed with a checkpoint and resumed traffic. The final dispatch lane is ready. The same three app archives and the eight sampled business, workspace and access tables were preserved across each upgrade. The final report Sass compiled byte-for-byte identically to the baseline. The local resume capsule indexes the receipts.

| Outcome | Weight | Result |
| --- | ---: | --- |
| Bootstrap compilation and inheritance | 45% | Plain Bootstrap controls passed in English LTR and Arabic RTL, light and dark. Regular buttons were 13 px, badges 11 px, text fields 34 px, and ordinary menu items used 10 px inline padding. The native checkbox, radio, switch, select, date and file fields inherited the palette and direction. The Arabic browser loaded the same release-specific screen CSS prepared by the operator. |
| Installed native and independent app workflows | 40% | Native Partners and Workboard forms fit in all four modes. A clean Partners backdrop click closed and returned focus. Workboard kept a dirty draft when requested and discarded it only after confirmation. A new task was created, moved to In progress and reopened after reload on the preceding candidate, then retained by the final upgrade. The saved partner and linked task reopened on the final candidate with scoped denial and focus return. The 390 px context controls and native 200% pagination, Notes and Workboard menu checks passed. |
| Release qualification and author handoff | 15% | The final deployment preserved the exact app packages and sampled rows. All 157 focused source checks passed across interface behavior, the upgrade guard, planning and asset preparation. The [author guidance](ui-author-patterns.md#bootstrap-theme-defaults) records the standard Bootstrap and shared component entry points. |

All three outcomes passed, for 100/100 weighted scope. The Arabic checks covered layout and controls. Some installed app copy is still English. Pages and Documents can build on this theme in their next installed adoption pass.
