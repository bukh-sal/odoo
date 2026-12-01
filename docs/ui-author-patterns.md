# Shared application interface patterns

## Bootstrap theme defaults

The installed web client compiles the Meridian theme into its Bootstrap styles. Ordinary Bootstrap classes inherit the platform typography, spacing, palette and control sizes across both themes. Use component classes such as `btn btn-primary`, `form-control`, `form-select`, `table table-sm`, `badge rounded-pill text-bg-primary` and standard layout utilities such as `gap-2` and `ps-3`. Keep start and end spacing logical for Arabic. Use shared menu, dialog and form components when you need their focus, keyboard, anchoring and dismissal behavior. [Theme scope and supported exceptions](meridian-bootstrap-theme.md)

## Phase2 shared surfaces (introduced47; corrected core48 installed)

Import `ContextNav` from `@web/interface/context_nav`, `Badge` from
`@web/interface/badge`, and `RecordHeader`/`RecordLayout` from
`@web/interface/record_layout`. These are inventoried backend components;
they do not import a private application or fetch its data. The native Shell
now uses ContextNav's default menu presentation. The corrected core48 is on
the Partners12 review site; the separate empty site remains45. Private12 now
consumes these components in its installed native directory/organization/person
workflow. The scoped counts, single proven record heading and304px contact
aside passed bounded visual/workflow checks. Private13 now refreshes counts after confirmed native save/archive/unarchive
through fresh scoped reads. Installed core50+ supplies scoped native field DOM identities and
required-error focus/invalid semantics; apps keep original architecture keys.
Shared record-card surface/header metrics match the measured reference role.
This is one independent consumer, not final phase2 or broad adoption proof.

```xml
<ContextNav label="navigationLabel" groups="navigationGroups" onNavigate.bind="navigate">
  <t t-set-slot="footer"><p t-esc="scopeDescription"/></t>
</ContextNav>
<RecordHeader title="recordTitle" initials="recordInitials">
  <t t-set-slot="state"><Badge label="statusLabel" variant="'neutral'"/></t>
  <t t-set-slot="metadata"><bdi t-esc="recordSubtitle"/></t>
  <t t-set-slot="actions"><button class="btn btn-primary" t-on-click="edit">Edit</button></t>
</RecordHeader>
<RecordLayout showAside="hasRelatedContent" asideLabel="relatedLabel">
  <RecordSection title="mainLabel"><t t-call="my.app.CurrentFacts"/></RecordSection>
  <t t-set-slot="aside"><RecordSection title="relatedLabel"><t t-call="my.app.CurrentRelations"/></RecordSection></t>
</RecordLayout>
```

Context groups have unique `id`, optional plain `label`, and `items`. An item
has unique `id`, resolved plain `label`, optional semantic `icon`, internal
`href`, boolean `current`/`disabled`, optional nonnegative exact `count` and
accessible `countLabel`. Nested `children` make a disclosure; `expanded:false`
starts it closed. IDs follow existing stable DOM-key bounds. A zero count
renders; omit an unknown count rather than pretending it is zero. The app
owns the scoped query, error handling and disposal. Do not retain a count
across an access/workspace change without fresh validation.

Ordinary activation awaits `onNavigate(item,event)`; return false to refuse.
Modified-click links retain native new-tab behavior. Up/Down/Home/End move
between visible enabled controls without activating a destination. Tab and
Enter keep normal link/button behavior. An optional async `onToggle(id,next)`
can refuse disclosure. Late results cannot reopen removed/unmounted items.
This is hierarchical navigation, not a document permission model or a complete
ARIA document-tree editor. Pages will compose its tree behavior over the same
row/disclosure vocabulary under its own phase plan.

Badge variants are `neutral`, `info`, `success`, `warning`, `danger`; the label
always explains the state. Native badge-field decorations use the same theme
roles. Explicit legacy color fields retain their meaning. RecordHeader supplies
title/avatar/state/metadata/actions; RecordLayout reserves its304px aside only
when a slot exists and `showAside` is true, then stacks it at smaller widths.
Keep Edit/Save/validation in the ordinary native controller or the app's real
revision-checked owner; these components never persist data or infer authority.

Source47 also exposes an optional native context composition in the existing
trusted UI registry:

```js
registry.category("context_navigation").add("my.plugin", {
    Component: MyContext,
    tone: "blue",
});
```

The component receives `groups`, `contextTitle`, `onNavigate`, `revision` and
`workspaceId`. Reuse ContextNav and delegate menu selection to `onNavigate`;
query domain counts through ordinary scoped services, cancel/ignore stale
responses and clear denied data. Selection follows the current accessible app,
not an arbitrary browser key. A rendering/lifecycle failure falls back to the
normal authorized menu groups. The tone is optional presentation metadata from
`neutral`, `amber`, `green`, `blue`, `violet`, `slate`; unknown values fall back
to neutral. AppLayout accepts the same `tone` and an optional `contextIcon`.
Neither registry registration nor a tone confers server access.

Native list/form controllers have an overridable `createLabel` getter (default
New). List controllers may supply `collectionMeta` from truthful current data;
an unknown or limited count must not become an exact total. Existing query,
selection, grouping and paging remain native. The top-level list footer sits
outside the scrolling renderer; embedded/group pagination retains its own
native owner.

An existing readonly native record can opt into the shared header by returning
`{title, initials?, subtitle?, state?: {label, variant?}, meta?}` from its
FormController `recordHeading` getter. FormView forwards that content through
the existing Layout/ControlPanel slot beside the ordinary native controls.
Edit, New and dialogs retain their normal form layout. A title descriptor is a
convenience, not a restriction on author-owned templates or a second save path.

The shared rail editor stores only local presentation IDs/order per origin,
account, database and workspace. Default order and an explicitly empty rail
differ; All apps remains reachable. Revoked/unavailable app IDs are filtered
through the current menu. Failed browser storage retains the editor's choices
and reports failure; it cannot grant access. Help contains the keyboard hints
and links to real command/sidebar actions. New neutral card, overlay/elevation
and bounded tone tokens have both theme values. Basic installed48light/dark/
narrow checks pass; complete contrast/geometry and independent-app adoption
remain phase2 obligations.

Source41 also bridges Bootstrap's link RGB consumers and themed native-select
indicator. Taskfiles0.1.7 demonstrates adopting shared semantic colours without
changing layout, JavaScript, services or its justified component minimum.


The owned interface supplies shared presentation for native views and independent
apps. Apps own data, services, authority, routes and drafts. The earlier five-app
cohort is core0.2.41; [qualified combinations](ui-qualified-combinations.md) and the
[acceptance matrix](ui-delivery-acceptance.md) separate actual interaction proof,
unchanged-source applicability and the completed final041 canonical run.
The current Meridian work has a separate core48/Partners11 review site.
Its installed and pending refinements are tracked in the
[phase1 plan](meridian-phase1-plan.md).

| Pattern | First supported source | Author fallback |
| --- | --- | --- |
| PageHeader, StatusMessage, AppLayout and shared tokens/classes | core0.2.12 | Ordinary native views/styles; do not import missing exports. |
| TablePagination / standard below-table native paging | core0.2.16 | Existing native controller with supported UI on an older cohort. |
| Remembered context, shared Icon and breadcrumb array | introduced0.2.29; qualified packaging from0.2.30 | Native shell/action navigation. The029 asset-closure failure is preserved, not supported. |
| Author-selected page/dialog/sheet creation | core0.2.31 | Ordinary native creation; do not emulate uncertain saves. |
| RecordSection / RecordTabs | core0.2.33 | App-owned semantic sections with shared tokens. |
| Informational native frame / compact record navigation | core0.2.34 | Standard native record controller. |
| Named native table selection and keyboard return | core0.2.64 | Standard native selection. Custom tables need their own contextual names and focus return. |
| Named single-field save feedback | core0.2.65 | Keep an explicit required label and use native field validation. |
| Persistent native field descriptions | core0.2.66 | Use labelled editable controls and keep error text next to them. |

Declare the minimum for the exports/behavior actually used; these provisional
minimums are not a future stable ABI promise. The current exact five-app cohort
uses shared task/reminder/customer/document surfaces and the native Partners
reader/Edit model. Source40 has real desktop/narrow/theme/RTL/keyboard/native200%
and reduced-motion evidence. That does not automatically qualify another app's
layout, data transitions or browser combination.

## Header and actions

### Record action hierarchy

Use one filled `btn-primary` for the current workflow action, such as Save, Submit for review or Approve. A read-only scene can have no filled action. Keep routine Edit visible as `btn btn-outline-secondary`. The `PageHeader` actions slot gives these secondary buttons the shared quiet treatment. In custom headers and panels use `btn btn-outline-secondary mp-action-quiet` for the same appearance.

Use `btn btn-secondary mp-action-overflow` for an icon-only action menu. Provide an accessible name and expose the trigger when there are actionable menu items. Native forms reuse the same quiet Edit and overflow styles while keeping their existing menu, focus and keyboard handling. Apply this hierarchy to actions at the current level of the interface. An editor toolbar can keep a descriptive label such as More tools.

Keep native selection and validation in the owning list and form controllers. Keep a visible field label so the control and its notification can be understood together. Test Clear selection with a keyboard and confirm focus returns to the list while the current search stays applied. Check the save failure with a blank required field and confirm it receives focus. [Installed selection](meridian-phase4-plan.md#installed-native-selection-result) and [installed validation](meridian-phase4-plan.md#installed-field-feedback-and-preferences-result)

Editable native form fields show their current invalid message under the control and add that message to its accessible description. Keep editable field widgets outside heading elements so their feedback stays out of the document outline. Preserve the field's current help text and use a stable, separate page heading. In a custom form, link the persistent feedback to the control with `aria-describedby` and remove only that reference when the error clears. [Installed inline validation](meridian-phase4-plan.md#installed-persistent-field-result)

### Native identity cells

The native field registry supplies `mp_identity` from core0.2.42. It presents
an already-loaded char value with decorative initials and optional secondary
char text. Partners0.1.11 is its first consumer. Installed44 verifies the
structured layout, keyboard opening and filter/Back behavior. Source45 refines
the text rhythm and direction isolation; its installed qualification is pending.

```xml
<field name="name" widget="mp_identity"
       options="{'secondary_field': 'email'}" width="300px"/>
```

The ordinary field-dependency mechanism loads the selected secondary char field.
Choose a field the current user may read. Hidden columns provide presentation
choices and do not grant field access. The widget makes no request, escapes both
values and delegates editing to the native CharField with the same record.
The app retains validation, revision checks and authority. Shared typography,
identity tile, muted text and direction isolation belong to web; app authors
should reuse those styles. Set domain-specific columns and actions in the view.

For balanced native record sections, use an outer `<group col="2">` containing
two ordinary inner `<group>` declarations. The native OuterGroup producer gives
each a `col-lg-6` width and stacks them on narrow screens. A flat `col="4"`
inner group sizes tracks from content and does not guarantee equal field columns;
the installed Partners1.4 counterexample demonstrates the difference. Keep
revision-CAS fields invisible but loaded when an app controller requires them.
Standard TextField supports char with `line_breaks: False` and autosizing for
soft-wrapped names; keep server length/content validation. Apps own the choice
of fields, sections and meaningful related actions; shared styles own appearance.

Import components through their public web module names:

```js
import { PageHeader } from "@web/interface/page_header";
import { StatusMessage } from "@web/interface/status_message";
import { AppLayout } from "@web/interface/app_layout";
import { _t } from "@web/core/l10n/translation";

// On the owning Owl component:
static components = { PageHeader, StatusMessage, AppLayout };
get pageTitle() { return _t("Shared work"); }
```

```xml
<PageHeader title="pageTitle" subtitle="state.description" count="state.total">
  <t t-set-slot="actions">
    <button t-if="state.canCreate" class="btn btn-primary"
            t-att-disabled="state.loading" t-on-click="create">New record</button>
  </t>
</PageHeader>
```

`title` is required. Optional props are `eyebrow`, `subtitle`, `count` and
`countLabel`; named slots are `breadcrumbs` and `actions`. Zero is a real count.
If supplying `countLabel`, provide the complete localized accessible description,
including its number; otherwise the visible number remains accessible. Titles
and descriptions are escaped. Counts and action availability must come from the
current app state; the component performs no request or authorization.

Use one primary action per working context. Other actions use native secondary
or outline buttons. A pinned revision's download and the current file's download
are distinct choices; their styling must not imply that a pin advanced. Allow
translated labels and identifiers to wrap. Use `_t` for labels passed as
JavaScript expressions, and preserve ordinary template translation for text.

## Context and work area

```xml
<AppLayout contextTitle="contextTitle" contentLabel="pageTitle">
  <t t-set-slot="context">
    <nav t-att-aria-label="contextTitle">
      <button data-mp-context-destination="" t-on-click="selectAll">All records</button>
      <!-- Current, authorized app destinations belong here. -->
    </nav>
  </t>
  <PageHeader title="pageTitle"/>
  <!-- The owning app renders its data and dialogs. -->
</AppLayout>
```

`contextTitle` labels the pane and narrow opener. Optional `contentLabel` names
the main work area, `showContext` controls whether the pane exists, and
`className` attaches app-specific root classes. Context is264px on desktop; the
core supplies a labelled opener at narrow widths. The content region remains
mounted when the context opens. Closing by Escape requests focus on the opener;
choosing an explicitly marked destination requests focus in the work area.
Modified/middle clicks retain ordinary new-tab behavior. A nested control that
already handled Escape keeps ownership of that event.

Mark actual destinations, rather than a whole pane, a search field, filter or
create button. Let the app own selection, query, paging and action state. Do not
add a second context column or custom mobile opener inside this component.
When `showContext` becomes false, its context slot is removed; the default slot
remains. This is presentation behavior, not a permission boundary or draft store.
The source focus-request checks do not substitute for browser focus/draft checks.

### Shared shell, context, icons and breadcrumbs

Introduced in0.2.29; ADR0092 corrected an actual asset-closure failure in0.2.30.
Current40 installed context collapse, palette, scope and focus evidence passes.
The failed029 record remains historical; its component API was unchanged.

Pass `contextKey="'your.stable.plugin.id'"` to `AppLayout` to remember desktop
collapse. The key must be a stable identifier, never a translated title, record ID,
URL or draft. The native shell uses the existing menu's `pluginID` automatically.
The preference is a device-local boolean scoped to browser origin, authenticated
user and application; it is shared across that user's workspaces on the origin,
not synced to other devices. Missing identity or blocked storage leaves an
ephemeral working control. It confers no authority and stores no business state.

Expanded context remains264px. Desktop collapse removes that column while
retaining the work area and its component/draft. The single labelled control is
in the shell topbar for both native and custom actions; action teardown removes
the custom portal. Outside Shell/in dialogs, AppLayout provides its local control.
Nested layouts do not inherit the outer shell's portal destination. Narrow
navigation remains an independent transient drawer, with Escape/selection/focus
behavior, rather than inheriting an unusable collapsed desktop state.

Use the shared local SVG primitive instead of new font-icon dependencies:

```js
import { Icon } from "@web/interface/icon";
// static components = { Icon, ...otherComponents };
```

```xml
<button type="button" aria-label="Previous record" t-on-click="previous">
  <Icon name="'chevron-left'" directional="true"/>
</button>
```

`name` is a pinned semantic name; `size` defaults18, `className` is optional.
Icons are decorative unless a meaningful `label` is supplied. The containing
control still needs a name. Mark only directional navigation icons `directional`;
ordinary objects must not mirror in RTL. Explicit FA/OI aliases bridge existing
native declarations; unknown names use the neutral box fallback. Image icon paths
on native ViewButton remain image paths. Existing legacy fonts are retained for
unmigrated native/app uses; this does not claim every icon has been replaced.
Geometry is Lucide0.468.0, without React/runtime lookup/CDN; exact ISC/Feather
notice and per-module hashes are in `web/static/lib/lucide/`.

`PageHeader` also accepts a `breadcrumbs` array of `{id, label, href?, onSelected?}`.
Use stable IDs, escaped readable labels and real root-relative/HTTP(S) links.
Unsafe schemes, protocol-relative/control-character/backslash destinations are
not rendered as links. The final item is current. `onSelected` delegates an
ordinary click to the owner's existing route/dirty-leave lifecycle; modified
clicks retain the link's normal behavior. The trail never stores or optimistically
changes a selected record. The previous `breadcrumbs` slot remains supported.
This is shared presentation, not a universal record schema or contribution API.

Native actions already use the core Shell's contextual navigation. Keep their
single action container and inherited save/leave handlers; do not wrap a native
form in a second application shell.

## Feedback, drafts and unavailable state

```xml
<StatusMessage t-if="state.error" kind="'error'" message="state.error">
  <t t-set-slot="actions">
    <button class="btn btn-outline-secondary" t-on-click="reload">Reload</button>
  </t>
</StatusMessage>
```

Kinds are `loading`, `empty`, `info`, `success`, `warning` and `error`; optional
props are `title` and `message`. The default slot accepts caller content and the
`actions` slot accepts caller buttons. Error uses `role="alert"`; other kinds
use `role="status"`. Text is escaped. Announce meaningful transitions, avoiding
unnecessary repeated live messages during ordinary typing.

The app distinguishes an empty collection, no filter matches and unavailable
data. A denied request must not turn old data into successful empty guidance.
Known authority loss must clear or hide protected content, with fresh recovery
through the normal scoped APIs. Feedback itself never fetches, retries or grants
access. Scope switching and deployment/release checks remain mandatory.

Keep dirty and uncertain submissions in the owning app. Use the native Dialog
and action leave hooks for confirmation, with explicit cancel/keep choices and
focus restoration. Preserve one submission identity and its original input after
an uncertain response. Do not silently resend with a new identity, discard a
draft on refresh, or present an unconfirmed write as saved.

## Native records and optional related work

Prefer normal native list/form/search declarations, fields and widgets. Use
`oe_title` around the real name field, labelled native groups for sections, and
the platform's revision-aware model/controller where required. Preserve required
field, readonly, save and conflict behavior.

An optional companion can inherit a provider's native view and register its own
`view_widgets` component. Declare the view contribution and extension target in
the companion manifest, with explicit provider dependencies. Use
`standardWidgetProps`; read a loaded public record UUID rather than treating the
native integer `resId` as a service identity. Do not add a computed business field
or a core business destination merely to create a related-work link.

Check current companion availability before showing and acting. A stale success
must not overwrite a newer denial or a changed record. Use the normal action
service and validated action context; the destination still authorizes the
original actor, workspace and record. Keep the native action service's dirty
record guard. Browser verification must cover save/cancel and companion absence;
source widget tests only establish the producer/consumer and refusal logic.

Use `.mp-record-title`, `.mp-record-surface`, `.mp-record-section`,
`.mp-record-section-title`, `.mp-record-actions` and `.mp-identifier` where useful.
Identifiers can be directionally isolated; human names follow the document's
language and direction. Specialized task boards and version histories remain
app-owned content within this common structure.

## Cross-app document references

An app can expose an explicit, authorized document/version link in a new tab,
with `rel="noopener noreferrer"` and an accessible new-tab hint. Retain exact
workspace, public document identity and pinned version; validate them at the
destination. Returning to the original tab should preserve task, list and query
state. A missing or revoked pin must not silently substitute current bytes.
Do not introduce arbitrary return URLs or rewrite a stored reference to simulate
navigation history. Download and compare actual version bytes in qualification.

## Styles, theme and fallback

Use core tokens for canvas, surfaces, ink, muted text, borders, action colours,
links, focus and semantic error/warning/success colours. Light defaults and the
existing native dark bundle both define these tokens. Use logical inline/block
spacing, the shared26/34px title,34px controls,36px search,44px minimum rows and
264px context. Let content grow; constrain internal boards rather than causing
page overflow. Preserve native field widgets, names and model paging callbacks. Lists use the
shared below-table paginator; form record traversal remains distinct.

Keep app styles scoped to their root or owned dialog content. Avoid broad
`h1`, `h2`, button or field overrides that restyle shared children. Use a native
secondary action rather than adding another visual button vocabulary. The
core's guarded manifest extension permits appended explicit inventoried files
under `web/static/src/interface/`; it does not make arbitrary asset graph edits
or native declaration changes presentation-only. All trusted source still needs
normal reviewed immutable packaging and lifecycle approval.

For an app that cannot require these component exports yet, existing native
views and shared token/class styling are the fallback. Do not import unavailable
modules and hope a runtime branch will hide the error. State the actual supported
core/app combinations. Desktop/narrow, dark/light, Arabic/RTL, long labels,
keyboard,200%zoom, reduced motion and rendered contrast are still required
qualification; token reuse or passing source mocks establishes none of them.


Pending dialog drafts belong to the client action, not only a modal's close
button. Register the action with useSetupAction from @web/search/action_hook;
track pending editor/comment callbacks, include saving and uncertain states,
and unregister on modal unmount. Refuse action leave while pending; the existing
explicit Keep editing/Discard flow remains the choice boundary. Workboard0.2.14
now follows this same existing pattern as Documents. beforeunload alone does
not protect browser-history or app-action navigation.

For a single native multiline field without a label, declare a single-column
group (col="1") so the normal form grid allocates the full width. Partners0.1.2
uses this for Notes. Do not add an app-named shared CSS exception.


Native collection candidate0.2.16 uses the existing ControlPanel display object
with a table presentation variant; optional description is plain text. Standard
native lists use the shared header/query/footer layout without an app selector.
Custom collections may import TablePagination from @web/interface/table_pagination
and declare core>=0.2.16. Supply actual offset/limit/total and an awaited onUpdate
callback; the component never advances model state optimistically. updateTotal
means the count is limited and permits an explicit exact-count action, not a
fabricated last page. Groups and embedded tables must supply their own callback
scope and disable duplicate global pager hotkeys. A custom native renderer that
replaces ListRenderer owns accepting/rendering the optional pagination input.
Native form record traversal and non-table Kanban navigation remain separate.
The shared paginator uses modern container sizing for narrow grouped footers.
Installed native multi-page/grouped-list and current narrow/zoom checks are
bounded to the recorded browser/cohort, not every custom renderer.


Native collection pagination uses the current model offset/limit/total and existing onUpdate callback. TablePagination accepts optional isGrouped for honest group totals; nested consumers supply their own grouping/count scope. The flag changes wording only, never queries or permissions. Single pages show a quiet count; limited counts never invent a final page.


Native record forms select the shared ControlPanel record frame automatically; in-dialog forms retain their ordinary footer. RecordNavigation consumes the existing loaded-ID offset/limit1/count/onUpdate, names the loaded scope honestly and does not wrap or advance optimistically. The ordinary form save, validation, revision CAS and save-on-leave behavior remain. FormStatusIndicator describes its own explicit pending commands and the actual model/local-field dirty/valid state; failed/refused callbacks do not become Saved. Native input hooks provide a title fallback from field metadata without overriding app labels/ARIA/title. Authors should still supply visible labels or section context; this is not a replacement for app semantics.

## Native read-first records

Standard full-page native existing records read before editing; named Edit enters the existing model mode, explicit successful Save/Discard returns to reading. New/dialog/custom persistence/forcedreadonly flows keep their own contract. Native widgets still own their behavior; reading mode is presentation, never write authority or an immutable-view/sandbox guarantee. Backend current scope/revision guards decide every mutation. Original native save-on-leave/visibility remains while editing; do not advertise manual-save-only semantics. No app ID or extra author registry/flag is needed. Native Save/conflict/Discard and current access were exercised on36; the same
record controller/app bytes remain exact in40. Discard restores its loaded
snapshot; explicitly reopen to fetch a newer saved revision.

## Related-record preview styles

Inside an existing `.mp-record-surface`, use `.mp-record-section-header` for a
named `.mp-record-section-title` and normal action. A semantic list can use
`.mp-related-records`/`.mp-related-record`, a real link or button with
`.mp-related-record-title`, and an optional `.mp-record-state`. Styles only own
logical spacing, wrapping, tokens and focus; the app owns current-authority
reads, empty/error/loading states, honest bounded results and destinations.
Show a returned subset as a preview, never infer a total from page length.
Clear stale rows on scope/record/access loss and recheck before acting. These
styles require the qualified successor; do not import unavailable exports or
invent a disabled feature solely to fill the design.

A native client action should provide its existing static translated displayName
so the action service can name browser title/breadcrumbs. Use ordinary action
service/additionalContext for a cross-app task handoff, and let the receiving app
explicitly validate/consume that UUID before its normal scoped read. A plain
full browser link is not a substitute for the native action dirty-leave guard.
Delivery1.7 demonstrates shared related-record styles with actual current reads,
bounded has_more guidance and a fresh existing context check before task action;
no core business registry is required. Current Delivery0.1.10 is installed and
exercised with Partners0.1.10 and Workboard0.2.19; older examples are historical.

An application can build a compact read-first summary directly in native XML:
readonly fields in a semantic definition list, a shared mp-record-surface and
mp-record-section-header, honest missing-value text and shared status styling.
Keep the full existing fields in explicit Edit/new; mode classes control only
presentation. Partners0.1.6 demonstrates this without a new widget or request.
Retain loaded readonly revision/CAS and server authority. Native labels/fields
remain localized/escaped through the ordinary renderer. Verify no duplicated
visible controls in either mode. Native relation links received the recorded shared dark contrast correction.
Token reuse around a field alone does not restyle its own legacy Sass; inspect
actual computed colors and focus on your app's final surface.

The native Shell and Owl AppLayout use the normal web host's reactive UI service
for breakpoint presentation. Standalone AppLayout and dialog fallback mean no
shell portal is required; they still use the ordinary web service environment.
Do not build another matchMedia store or read env.isSmall alone for a component
that must redraw on resize. This changes no application routes or authority.

## Author-selected creation

Use action context `create_surface` with `page`, `dialog` or `sheet`. Absence
preserves existing native behavior, including editable lists; an explicit choice
overrides inline creation after the existing edited-row leave decision succeeds.
For dialog/sheet, optional `create_form_view_ref` selects a creation-only native
form. Page uses the action's declared ordinary form. Existing-record links keep
their ordinary durable reader and explicit Edit. Choose by workflow, not field
count. An invalid surface refuses before opening a form.

Dialog/sheet use the actual native View, application model override and server
validation. Expand changes the same mounted form to fullscreen, with no save,
navigation or draft serialization. Cancel, header close and Escape share the
dirty-draft decision; these creation surfaces suppress automatic visibility or
leave saves. Native ORM creation is not idempotent: a lost response is uncertain
and blocks blind retry. A confirmed save followed by failed list refresh is
labelled created. Presentation never grants authority.

Custom app forms can reuse `CreationSurfaceDialog` and `RecordCreationHeader`
from `@web/views/view_dialogs/record_create_dialog`, with a required guarded
`requestClose` and ordinary web UI service. The app still owns persistence and
partial outcomes. Workboard's task-plus-personal-reminder flow confirms task
identity first, then schedules with a separate immutable key; it can retry the
reminder or finish with the saved task without pretending to roll it back.
Installed creation31/32 and record34 prove the compact/native surfaces and
normal task-plus-reminder outcome. Current archives are unchanged; app authors
still qualify their own partial, uncertain and leave outcomes.
## Informational records and app-owned sections

`RecordSection` and `RecordTabs` require core>=0.2.33. Use `RecordSection` for a truthful informational card (title, optional icon,
heading level, action/default slots), and controlled `RecordTabs` for section
navigation. The owner supplies stable unique tab/panel IDs, current selection and
an awaited selection callback. Tabs support manual keyboard activation, logical
arrow navigation and Home/End. Keep panels mounted while hidden when their draft
must survive selection and await the owner's existing leave veto. Pages uses these tabs in its page inspector, with one stable Page info panel for details and version history. The opener names the tool and Escape restores focus to that opener. The components do
not fetch records, infer permissions, register business contributions or persist
application state.

An author supplying a primary readonly body title can opt into the native
control-panel `recordBodyTitle` presentation. Ordinary forms, New, native
save/validation/revision handling and record traversal keep their defaults. Keep
an explicit Edit surface rather than pretending informational widgets are native
edit fields.

Partners demonstrates a **trusted, app-owned native seam**:
`registry.category("dev.local.partners.record_sections")`. A descriptor has a
unique namespaced `id`, plain `label`, finite `order` and Owl `Component`. The
owner passes the loaded native `record`, `readonly`,
`onAvailabilityChange({ available, summary })` and `registerLeaveGuard(fn)` (which
returns an unregister callback). Availability follows a fresh authorized read,
including after focus or identity changes. Report after initial mount; keep props
and callbacks stable so selecting a tab does not restart provider requests. Clear
old data on denial, ignore stale replies and hide unavailable providers. A provider
error must not destroy the owner's overview. No unavailable app is represented by
a fabricated zero or a placeholder finance summary.

This seam is not the frozen `ui.slots` protocol, which remains actions-only, and
does not grant access or sandbox trusted code. Other record-owning apps may expose
their own explicit content seam while reusing the same core cards/navigation.
Document the exact qualified owner/provider combination. Backend scope, current
capabilities, release identity and revision checks remain authoritative.

Core>=0.2.34 derives informational framing from an existing readonly record; New, Edit and dialogs retain their ordinary layout even when an author keeps recordBodyTitle set. RecordNavigation compact is presentation-only and retains the full accessible status and loaded-ID callback. Partners>=0.1.10 resolves actual native TranslatedString descriptors after translation readiness, retaining plain-label validation; component literal props can use native .translate.


## A reusable informational section

Use the exported card and controlled tabs without teaching core an app model:

```js
import { RecordSection, RecordTabs } from "@web/interface/record_sections";
// static components = { RecordSection, RecordTabs, ... };
// The owner supplies localized plain labels and unique DOM panel IDs.
get sectionItems() {
    return [
        { id: "overview", panelId: "customer-overview", label: String(_t("Overview")) },
        { id: "work", panelId: "customer-work", label: String(_t("Work")) },
    ];
}
async selectSection(id) {
    if (!(await this.mayLeaveCurrentSection())) return false;
    this.state.section = id;
    return true;
}
```

```xml
<RecordTabs items="sectionItems" idPrefix="'customer-sections'"
            selectedId="state.section" onSelect.bind="selectSection"/>
<div id="customer-overview" role="tabpanel"
     aria-labelledby="customer-sections-tab-overview"
     t-att-hidden="state.section !== 'overview'">
  <RecordSection title.translate="Relationship" icon="'users'">
    <!-- Escaped, currently authorized owner data; honest missing values. -->
  </RecordSection>
</div>
```

Initialize the owner's `state.section` to `overview`, and resolve these labels
in the mounted owner after translation readiness. `RecordTabs` requires plain
strings; do not pass an early lazy `TranslatedString` descriptor as its label.
The owner must render every declared panel with matching ID/label, including
its Work panel; the excerpt only shows Overview. Keep drafts mounted when
needed. A section label is not permission or a promise of unavailable data.
Do not fetch from a rendering getter or optimistically change the selected tab
before the owning leave decision. Partners/Delivery supply the actual optional
provider example; Documents and Workboard supply independent page/sheet usage.

## Current error, focus and qualification guidance

The shared native missing/access-page dialog has fixed translated recovery copy,
one concurrent presentation per environment and no automatic request/save retry.
Apps retain explicit owner dialogs/notifications and business conflict handling.
Do not pass server exception text into a business-facing empty state. A fresh
known denial clears/hides cached protected content; it cannot erase bytes the
browser already rendered or downloaded.

Native button focus maps to the shared2px token in light/dark. App-local normal
CSS overrides remain available; qualify contrast against actual backgrounds.
Use logical properties and directionally isolate identifiers rather than forcing
whole human-name sections LTR. Respect prefers-reduced-motion in app animation.
Current browser CDP media proof is genuine browser preference emulation, not an
OS-setting or formal accessibility certification.

Before declaring another app ready, exercise its useful workflow in the in-app
browser: loading/empty/filter/error, draft/save/cancel/conflict, current access,
optional provider absence, keyboard/focus, desktop/narrow, both themes, actual
locale/RTL and200%zoom. Shared source tests cannot replace those checks. Retain
exact app versions/digests and install them through normal immutable delivery.

## Theme-safe app metadata and links

Use `var(--mp-ui-muted)` for explanatory/version text, `--mp-ui-line` for ordinary
borders, and the existing danger surface/line/ink trio for errors. Do not hardcode
a light-only grey in an app. Taskfiles0.1.7 uses these tokens; actual installed
metadata measures6.002:1 light and7.875:1 dark against its sheet surface. Ordinary
links inherit the shared Bootstrap RGB bridge in41; hex `--link-color` alone did
not affect Bootstrap's RGBA consumer. Keep navigation, focus and hover semantic.

Native `.form-select` retains its native geometry and validation-image layer.
Apps should not replace the indicator with their own light-only background image.
These are presentation fixes, not reasons to invent new backend compatibility
restrictions. Declare minima from the components/behavior actually consumed.


### Native table page size and form identity (core49; corrected50)

TablePagination has optional withPageSize=true; absent/false retains the prior
component contract. Top-level native lists enable it, ungrouped and nonempty;
embedded/group views keep their existing owners. Options10/25/50/100 include a
nonstandard current native limit. Selection calls existing onUpdate with offset0
and chosen limit; the model owns results, dirty-save veto and error state. A
rejected load retains current value and data. Do not implement a second paging
store or client-only paging over a partial server result.

FormRenderer and controller-owned button-box subviews supply instance-scoped
DOM IDs. App architecture field IDs, label declarations and metadata keys stay
unchanged; do not hardcode generated input IDs or strip IDs from background
forms. Existing native save validation requests focus only in its originating
current form; Field patch readiness updates aria-invalid and finishes the
request after rendering. Dialog/sheet/full-page persistence and uncertainty
handling remain with the native owner. Installed nested required refusal is
proved; this is not a universal form-widget or formal accessibility claim.


### App-owned navigation freshness

The installed Partners13 consumer uses existing native onRecordSaved(record,
changes) and its own Record subclass public archive/unarchive wrappers. Await
and preserve native results/errors; only a confirmed change emits an app-owned
workspace freshness hint. This is a local UI event, not an event-transport topic
or an authorization decision. No record data or calculated counts travel in
it. A hint failure must not turn a committed save into an apparent failure.

A context component listens with the existing useBus hook, checks current scope
and disposal, and reuses its normal fresh authorization/context and ORM reads.
Clear/ignore stale counts during denial, cancellation and workspace changes;
do not optimistically add/subtract. Native archive bypasses the saved callback,
so test all supported mutation paths. Keep outside-tab freshness on ordinary
focus/navigation unless the app deliberately implements an actual subscription.
The real installed example proves create/archive/unarchive without navigation;
this does not claim arbitrary-app mutation coverage or live cross-tab updates.
### Related-record return

Ordinary native many2one links request a fresh server form action. On the same
page, a plain form action may reuse an existing real form ancestor through the
native restore/leave path when model, effective exported record, selected form
and complete context match. This avoids repeated parent breadcrumbs. New tabs,
dialogs, explicit stack/props/leave options, custom action semantics and context
or view differences retain ordinary new-action behavior. Do not match labels or
parse routes to infer record identity; navigation reuse grants no authority and
does not replace current server reads. A trusted custom action caller can opt
in with preferExistingRecord:true under the same conservative rules. Callers
requiring a new action should leave the preference absent.

Native related-record, breadcrumb and action new-window hrefs use the existing
router serializer with inheritLockedKeys:true. It carries only router-registered
page context; do not copy all current route parameters or parse workspace in
individual fields. Default serializer behavior stays unchanged; explicit
destination values remain explicit. Server authorization still owns access.

Native leave decisions flush pending input via root.isDirty before saving;
invalid parsed input can exist with unchanged model data and must not be treated
as a pristine draft. Creation surfaces keep preventAutoSave and their own
discard decision, save uncertainty and single-submit semantics. Do not add
arbitrary UI delays or save-on-navigation code in each app to compensate for
pending input; use the native owner and its validation/error handling.

The installed54 example proves an organization sheet, full-page person creation,
required-field leave refusal and a two-editor CAS conflict. Keep refused edits
inspectable. Native Discard returns to the last loaded local snapshot; an explicit
reopen reads the latest saved version. Do not label Discard as Reload latest or
automatically retry stale writes. A richer app editor can offer explicit latest-
revision review through its own durable revision workflow, retaining the same
save/authorization/conflict rules. Creation presentation does not change these
transaction semantics. A bare model deep link currently renders a standalone
native form without an application context sidebar; it still has the app rail
and scoped normal reads. Do not claim it preserves an originating app layout.

### Identifier semantics and RTL

Declare email/phone/URL semantics with the appropriate native widget or existing
mp-identifier role in every supported form, including compact creation. A plain
Char field deliberately does not infer business meaning from its name. The
installed54 full reader isolates identifiers correctly; the compact Partners13
form omitted the role and reversed phone groups under real Arabic. Partners14
now declares the same role, and installed core55/app14 light dialog,390px form
and dark sheet show correct phone ordering. This closes that consumer finding,
not all RTL behavior: the shared pagination range still needs isolation. Keep human prose/names auto-
directional and do not force all fields LTR. Shared count/fallback-text isolation
also remains under review. Test actual native locale, input/caret and mixed text;
viewport mirroring or injected dir alone is insufficient evidence.

ContextNav already isolates item labels; its footer is an author-owned slot, so
isolate plain footer strings without imposing direction on arbitrary slot DOM:

```xml
<ContextNav groups="groups" label="title" onNavigate="onNavigate">
  <t t-set-slot="footer"><p><bdi t-esc="summary"/></p></t>
</ContextNav>
```

Core55 applies this same existing bdi pattern to strings owned by PageHeader
and native collection description/meta. Block alignment stays with the surrounding
layout; string direction follows its first strong character. Slots retain their
owner's semantics and escaped strings never become markup. Installed55/14 Arabic checks confirm these text roles while preserving natural
name direction and mirrored layout. Source tests alone do not establish visual
bidi ordering. Keep pagination/record range live-region and focus semantics when
isolating their owned strings; the current pager status is an open RTL finding.


### Ranges and comparison scale

Core56 keeps the outer pagination status/live/focus contract and isolates its
owned range/error text inside bdi. Prose/translated fallback follows first-strong
direction; valid compact current/total numeric position is explicitly LTR. Real
Arabic installed checks cover page1/page2 and record navigation. Preserve the
meaning of loaded records; a deep reload need not retain the original list IDs.

For visual comparisons, assert actual DOM innerWidth/innerHeight after any
viewport override. Do not infer CSS size from deprecated CDP DIP metrics or a
requested emulation size. Record CSS/DIP dimensions, native zoom and DPR. Current
reference90/live110 captures support structural measurements only, even with
matched CSS viewport. Never resize originals independently to claim fidelity.
See meridian-phase2-review.md; native100%/200% checks remain pending.

### Private record capability enforcement (core57 candidate)

For an independently shared native record, inherit `mp.resource.scoped` instead
of only `mp.workspace.scoped`. Declare `_mp_plugin_id`, a stored unique public
UUID field and `_mp_resource_actions` with exactly read/create/write/unlink/manage,
mapped to permission IDs in that installation's manifest. The owning model must
also be in its declared data.models. Roles/labels and capability sets belong to
the application, not to core.

In a private create handler, generate a UUID and call
`resource_access.register(model, uuid, member_capabilities=[...])` before ORM
creation, in the same transaction. Pass that UUID into the model's create call.
The owner/workspace are derived from current authoritative scope; no browser
marker can register a resource. Preserve the app's own field allowlist, mutation
markers, CAS and stable-submission receipt protocol. Rollback removes a failed
registration along with the failed creation.

Use `require(records, capability, action='read'|'write'|'unlink')` for additional
app capabilities. Normal inherited search/direct read/write paths apply the
declared action automatically. Sharing UI obtains management-only `policy()`
and submits `change_policy(expected_revision=..., member_capabilities=...,
grants=[{principal_id:...,capabilities:[...]}])`. The grant list is the complete
requested active assignment set, not native relation commands. Omitted previous
grants become revoked tombstones. A stale revision returns CONFLICT. Keep the
app's user-facing policy-change history/receipt and explain the workspace ceiling.

Owner/human workspace-admin management does not bypass base action/capability
checks. Viewer membership stays read-only. A service principal needs a valid
current scoped credential at use time; a record grant creates none. No helper
allows arbitrary models, browser SQL, sudo fallback or scope fabrication. Native
Python/SQL remains trusted, so app authors must not bypass their supported ORM
or service boundaries. This is not a sandbox.

The source checks and readonly pre-feature observation are recorded in
`meridian-phase3-progress.md`. Real native query/relation/cached read, concurrent
revoke/write and recovery qualification with the Pages consumer remain pending.


### Shared writing symbols (candidate58)

The existing Lucide0.468.0 palette includes generic writing/library glyphs:
bold/italic/underline/strike/code, headings1-3, list order, quote/table, undo/redo,
block grip, outline and library/template/home. Use Icon and declared semantic
names; manifest atoms use underscores (file_text), mapped to the same geometry.
85 selected glyphs; original66 remain exact. Provenance hashes and unchanged
ISC/Feather notices retained; no React/runtime package/app ID/editor in core.

### Contextual controls in a writing surface

Pages composes the WebClient popover (`usePopover` from `@web/core/popover/popover_hook`) and Dialog around one searchable list of choices. Use a real toolbar button or the editor's current paragraph as the anchor. The shared positioning supports logical `bottom-start`, viewport fit and RTL. Reuse Dialog when the viewport needs a more stable full-width interaction. The app owns the searchable entries, provider availability and the editor command.

On Escape, return focus to the opener if it still exists. For an in-editor invocation, return to the editor's retained selection. On outside click, let the destination receive focus. Before applying a delayed choice, verify the same editor, document and current editability. Test from a populated page and an empty paragraph, in narrow and native RTL layouts, and verify one real edit survives reload. Keep any test writes in a disposable fixture. [Worked installed example](meridian-phase3-review.md#installed-contextual-block-insertion) and [RTL check](meridian-phase3-review.md#installed-pages-in-arabic-right-to-left-layout).

## Choosing a native view or a custom surface

**Start with native views for a directory.** Partners declares its list, search, read/edit form and compact creation form in `views/partners.xml`. Its list uses the shared `mp_identity` field widget. The People and Organizations actions select `create_surface` as `dialog` and `sheet`, with `create_form_view_ref` pointing to the compact form. The main Partners action uses full-page creation. Put app-owned fields and defaults in those declarations. Keep save authority, revision checks and record scopes in the existing model and service. Test a full-page draft, cancel a compact draft and verify focus returns to the opener. [Installed Partners checks](meridian-phase4-plan.md#adoption-exit-review)

**Compose shared layout around a custom workflow.** In Workboard, `workboard.js` imports `AppLayout`, `PageHeader`, `QueryDisclosure` and `RecordSection` from `@web/interface`. Put navigation in the layout context, query controls in the appropriate disclosure and task discussion in a named record section. The board still owns its stage options, card movement, task revision and route return. Use the shared border and focus tokens across those surfaces. Verify a keyboard stage move takes effect after reload and focus remains usable when a card changes columns. [Installed Workboard example](meridian-workboard-reuse-plan.md#populated-board-and-author-example)

**Declare useful grouping choices for a native list.** Partners sets the existing view descriptor flag `hideCustomGroupBy` and declares Type in the mixed directory's search view. The People and Organizations actions point to a scoped search view. The filter menu and the backend's record scope serve separate jobs. Preserve the action's domain and verify grouping, archived search and return context on the installed view. [Installed example](meridian-desktop-refinement-plan.md#installed-desktop-exit)

**Keep a distinctive editor inside the same workspace.** In Pages, `pages.xml` places the library in `AppLayout` with `ContextNav`, `PageHeader`, `StatusMessage` and `TablePagination`. The open-page branch mounts its writing canvas at `t-ref="canvas"`. `pages.js` creates the editor there and retains the app’s own block commands, save states, revision recovery and sharing controls. Use shared icons, navigational focus and responsive behavior around the canvas. Check the same authorized page after reopening and verify a withdrawn share in a fresh session. [Installed Pages review](meridian-phase3-review.md) and [final recovery evidence](meridian-phase5-plan.md#installed-qualification-evidence-so-far)

Check the computed font of semantic headings inside a custom surface. Stock heading styles can supply their own family even when the parent uses the shared interface font. The Pages stylesheet explicitly inherits the family for its page title, prose headings and inspector headings. The app still chooses the editorial sizes and hierarchy. [Installed comparison and correction](meridian-phase5-plan.md#generation-16-comparison-and-targeted-pages-correction)

**Separate a directory from the edits it helps people make.** Pages Share uses `Dialog` and `TablePagination` for a scoped member lookup. The page policy supplies the complete existing assignments and the expected revision. Keep that draft separate from the current search results, then submit only through the app's reviewed command. The installed Pages 0.1.27 example reaches the sixth page and preserves an existing assignment while the operator searches for a different person. [Installed sharing example](meridian-phase5-plan.md#searchable-pages-sharing-directory)

The [qualified combinations](ui-qualified-combinations.md#meridian-desktop-qualification) identify the exact Meridian releases, the older recovery and removal scopes, and the open browser checks.
## Form layout across pages and dialogs

Put labels above controls and group related fields in the order people fill them in. Use the shared control, border, radius and focus tokens. Pair fields in columns when their relationship is clear, and keep longer text fields at the full width of their section. Use a quiet Cancel and place the filled Create action at the end of a compact dialog footer. Full-page editors can keep their primary action in the record header or at the end of the workflow.

Choose the surface according to the work. A few fields can fit in a dialog, while line items, calculations and related actions benefit from a page. Native read-first edits and managed creation use the shared form styling through their existing field groups. App-owned editors can apply the same spacing and hierarchy without adopting the native renderer.

Use a normal-sized field for a record's name. Give empty editable text and lookup fields a placeholder as well as a visible label. A short label is a good default when an example or lookup instruction adds little. Use a toggle for an editable on/off preference. Use a checkbox for selection or independent choices in a set. Put lifecycle changes such as Archive and Restore in record actions so users can find them without entering Edit. Display immutable classifications as record context, and let the create entry establish which entity the user is adding.

**Full-page transaction example.** Standalone Quotes uses the shared control and focus tokens, its own repeatable line fields, and one Save draft action beside the total. An invalid price stays next to its input and clears on correction. Save, calculation and discard decisions are app-owned. [Installed example](private-quotes-plan.md#standalone-editor-refinement)

For a short choice within a native form, set `widget="radio"`, `options="{'horizontal': True}"` and `class="mp-form-choices"` on the field. It uses a card-like treatment on the shared form surface and retains native radio selection, focus and keyboard behavior. Keep the label and options specific to the app.

Managed native creation opened through `create_surface` or `openRecordCreation` uses the same guarded dismissal for backdrop clicks, Escape, the header close button and Cancel. Pristine drafts close immediately. Dirty, invalid or uncertain drafts use the existing confirmation, and a pending save prevents dismissal. App-owned overlays can use the shared `Dialog` with `closeOnBackdrop` and their own guarded dismiss behavior. Existing generic dialogs use explicit dismissal by default, so confirmations and other stacked dialogs keep their current behavior.

### Regular fields and anchored menus

Use labelled native fields or `form-control` and `form-select` for ordinary app inputs. They inherit the regular field height, type, radius, placeholder treatment, and focus and invalid states. Distinguish an unset option with visible text. Use a concrete placeholder where a textual value benefits from an example. Labels remain visible. Keep an appropriate row count for multiline entry and use the existing compact classes for dense toolbar or row controls.

Regular fields use the `--mp-ui-field-line` boundary and one keyboard focus outline. Use `mp-choice-trigger` for a form choice, and `mp-choice-identity` for compact initials beside a person's visible name. Keep initials decorative when the full name is already announced. Use a person glyph for an unassigned choice. Provide a checked state in the accessibility tree as well as a visible check. A long list should scroll within its menu.

Use Dropdown for menu choices. A searchable or custom-body picker can use `usePopover` with `menu: true`, `arrow: false` and the appropriate start or end anchor. The menu variant provides the surface, offset and reduced-motion behavior. The consumer still owns choice semantics and state. Keep the browser's native controls for conventional selects, date and file entry where their interaction fits. [Installed examples](meridian-desktop-refinement-plan.md#shared-fields-and-anchored-menus)

### Worked example for dependent task choices

Workboard’s task form uses `Dropdown` and `DropdownItem` inside the shared creation dialog. Each button uses `mp-choice-trigger`, a visible field label and value linked with `aria-labelledby`. The checked option uses `role="menuitemradio"`, `aria-checked`, and the shared check icon. Use `bottom-fit` to align the menu with the field and `focusToggleOnClosed` to keep the keyboard sequence anchored to the trigger. Leave overlay positioning, focus and keyboard navigation to the shared component.

The task editor supplies the options from the currently available lists and stages. Choosing a different list updates the stage options and starts at that list’s first active stage. Clearing the list exposes standalone Status. Keep the existing save validation and revision handling in the app, and use the native `datetime-local` input for the due date. In your app, verify the chosen value, a dependency change, Escape, and save/reopen. Repeat the layout check in both themes, RTL and at native browser zoom. [Installed adoption](meridian-bootstrap-adoption.md)

For a local single-value list, open `SearchableChoicePanel` through that Popover. Pass stable string IDs, visible labels, the current value, and a selection callback. The component keeps focus in search, distinguishes the highlighted result from the committed selection, and uses Escape to dismiss. An empty string can represent an explicit unset choice such as Unassigned. The app owns which records are available and when to save the draft. Declare core 0.2.86 or newer for this shared asset. A nested picker can reuse the key and scroll helpers while keeping dedicated actions for traversal. [Searchable picker walkthrough](meridian-field-control-audit.md#installed-searchable-pickers)
