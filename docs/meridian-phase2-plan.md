# Phase2 - shared navigation, collections and record surfaces

> Phase record from November 2026. Use its requirements and observations for the matching item in [implementation status](implementation-status.md). Scheduling notes below describe the work at the time.

Activated16November2026 after the first installed phase1 comparison. Runtime
source839136685d3/core46/Partners11 is on fresh18740/config6 with14contacts.
The empty eight-addon45 counterpart is on18741/config1. Original demos stay
protected. The full [roadmap](meridian-fidelity-plan.md) remains the objective;
this plan does not substitute a narrower product or accept final visual fidelity.

Current continuation: initial47sourceb8820e7fb7d built and installed normally on
18740/config7 through219500f3.14layers/3763project files audited; all seven
captured business/authority tables exact. Installed palette660px/y80/radius10,
help and profile work; explicit zero pins survives reload, All apps remains
reachable and default order restores. Actual browser found two unaccepted
defects: table `border:0` reset inherited separator color to ink; the new palette
button used optional `closeMe` instead of required `close`. Source48 replaces
the shorthand with border-width only and uses close. Actual Owl reproduces the
old invalid handler and invokes close exactly once with the correction. The
permanent regression resolves the real template against its required callback
contract. Evidence `.local/meridian-phase2-browser047-01/`; preserve original
error/screenshot. Build/normal successor maintenance and installed recheck are
required before private12 adoption. No47phase2 acceptance or native replay.

Correction48/source3bc49adff46 is now built/audited14layers/3763project files
and installed once by410b7b60/hash1591c717 on18740/config8. Source delta versus47
is exactly two fixes plus three identities, with unchanged Partners11 archive.
Actual light separators are rgba204/204/204/.5, dark102/102/102/.2; rows45px.
The required close callback closes the palette and restores its opener's focus
without new errors.1440light/dark and390 have no document-wide x-overflow;
narrow renderer owns only genuine horizontal overflow, outer action scroll
reaches the footer (top783/bottom828 in844viewport). Profile/customizer works;
47's explicit-empty/reload/default proof retains its unchanged source boundary.
After48browser all seven captured tables,14protected targets, five private heads
and4047source inputs remain exact. Light restored/device overrides cleared;
reference39 remains open. Evidence `.local/meridian-phase2-browser048-01/`.
The narrow palette is functional but reserves excessive fullscreen blank space;
retain this critique for a coherent shared refinement. No full phase2 exit.

Private Partners12 source is implemented: registered shared context and ordinary
scoped active counts, declared native pages/group/icons, honest list result meta,
precise create labels, shared RecordHeader/Layout and no duplicated app grid CSS.
The existing reader publishes identity only after mount/current access, bound to
workspace/record/revision; known denial and owner-aware disposal clear it. Native
revision/persistence/sections/provider/leave guards remain.28Node/8Python cases
and17actual Owl templates plus seven mounted composition scenarios pass. Exact
archive404f66d1/40176bytes is deterministic across author/operator recipes,
validated locally but unadmitted/uninstalled; no model/service/security changes.
Evidence `.local/meridian-phase2-partners012-source-01/`.

Packaging refused the initial Lucide `building-2` manifest token before any
archive was written. Frozen manifest/manager icon IDs are identifier atoms
(letters/digits/underscores), while current Icon geometry names use hyphens.
The app now declares `building_2`, and its trusted context selects existing
building-2 geometry. Generic metadata-to-glyph normalization is required in
the next coherent core refinement, with no wire-schema expansion or app name
in core. Until then a failed optional context may show the neutral fallback
glyph for that page; its label/action remain available. This is a presentation
mapping limitation, not authority or a new prohibition on app-owned visuals.
Batch it with narrow palette geometry after the installed consumer review.

## Outcome and reference

Make native and custom views speak the same visual language: grouped context,
useful app navigation, quiet controls, collections with clear state and a
record reader whose identity/actions precede informational cards. Pages must
be able to use these pieces without copying Partners CSS. Keep the24px roomier
inset,264px sidebar,45px bordered rows, unified Lucide and visible focus.

Meridian sourcececb81593036 remains open in tab39/server94394. Current directory
pairs are browser045/046. A fresh1440x900 prototype record capture and its actual
DOM/geometry are in `.local/meridian-phase2-reference-01/`. The real app lacks
lead/vendor/finance/owner/activity domains: do not manufacture those rows,
balances, badge meanings, counts or inactive commands to fill the composition.

Source review found usable existing seams: native menu trees already represent
non-action groups; the manifest has page/icon declarations; shell_context and
the UI registry compose trusted application components; native Layout forwards
control-panel slots; FormController owns read/Edit/create/discard/leave; the
app's registered reader already owns contact/integration access checks. Use
these seams directly, preserving supported behavior rather than adding a new
navigation or authorization framework.

## Coherent implementation

### 1. Shared vocabulary and overlay surfaces

Extend role tokens in interface/foundation.css and foundation.dark.scss for
popover, subtle divider, neutral badge, overlay/elevation and optional bounded
accent tones. Keep app color names out of core. Tune surfaces.css,
record_sections.css, dialog/menu/command templates and their styles against the
prototype. Avoid another disconnected CSS theme. Preserve print and native
form/error behavior; use proper state tokens rather than removing semantic
success/warning/danger distinctions. Inspect actual rendered contrast.

Provide a small Badge export (escaped label, optional icon, bounded semantic
variant). Native badge fields consume the same ink/fill/border roles, including
uncolored Kind. No nearly-white neutral pill on dark backgrounds. Keep labels
and shapes so color is not the sole state signal. Controls share34px desktop
and44px coarse targets, consistent stroke/radius and focus treatment.

### 2. One sidebar pattern and useful shell controls

Add ContextNav as a data/slot component: labeled groups, icon/link/button rows,
current state, optional truthful count/badge, nested disclosure and footer.
Support real hrefs and modified-clicks; normal selection delegates to the owning
action/leave lifecycle. Validate keys and plain labels. Default native Shell
uses current filtered menu trees, rather than copying application markup.
AppLayout can use the same component. Its tree/disclosure variant supports
keyboard navigation and will be reused by Pages; implement only actual
presentation/state handling, not app data fetching.

Allow a trusted installed app to supply its native context component through a
private UI-registry composition keyed to the current plugin. It receives only
normal menu/action context and shared exports. It supplies domain counts via
ordinary scoped requests and handles loading/failure/disposal. The generic
shell performs no application-model queries. Menu icon data is projected from
the app's declared native pages/navigation; retain feature/page/ACL pruning,
foreign-root/cycle/blocked-action checks. No browser-authored count or registry
entry grants server access. Optional accent metadata is a bounded presentation
tone, with a neutral fallback; no arbitrary CSS/URL injection.

Use the same authorized apps in the launcher and command groups. Add accessible
pin/order preferences per browser/account/database/workspace, isolated from
authority. Null preference means default order; an explicit empty pin list is
valid. All apps stays reachable with zero pins. Offer checkboxes and move-up/
down controls instead of requiring drag. Filter stored IDs through current
accessible apps, bound/validate stored values, handle unavailable storage and
do not resurrect unavailable applications. Restore focus after customization.

Bring profile identity, appearance, sidebar customization and help onto the
reference menu grammar. Put keyboard hints in help/command results, not in
ordinary content headers. Expose no simulated inbox/chat/status controls when
no actual provider exists. Preserve fresh menu checks, release mismatch hiding,
new-tab workspace behavior and unsaved-action guards.

### 3. Native/custom collection grammar

Align title/subtitle/optional count metadata and a precise logical-end create
action. Provide an overridable native create-label getter and equivalent
shared header slots; default New remains valid without an author choice.
Partners chooses Create partner/Add person/Add organization. Search begins at
logical start, secondary filtering stays in one disclosure, and sort/selection/
bulk actions have a coherent toolbar state. Keep SearchModel, native queries,
ORM and authoritative sort/count/paging; never sort only the visible page.

Retain below-table Previous/numbered pages/Next; a single page shows a quiet
count. Fix scroll ownership so the query and footer do not create competing
vertical scrollers. Preserve genuine table-local horizontal overflow and sticky
headers. Prove optional columns, resize, filtered/no-results, grouping,
single/multi-select and at least two real pages. Avoid bulk actions the app
cannot safely perform with revision CAS; Partner's existing bulk-archive refusal
stays in place. Counts must distinguish any limited/estimated native result.

### 4. Record/header/aside and create/edit states

Add reusable RecordHeader/RecordLayout exports using title/initials, optional
state/metadata/actions and main/aside slots. The empty aside collapses. Native
FormView forwards a declarative record-heading slot supplied by an opted-in
controller; ControlPanel arranges the quiet breadcrumb above identity plus
existing action buttons. Use ordinary component slots rather than a global
DOM portal or duplicated app-owned Edit/Save implementation. Fallback forms,
new/edit/dialog modes still render their ordinary native controls.

Partners consumes those exports for its organization/person reader. Preserve
the reader's scoped context, contribution registry, current availability,
contact query bounds, dirty contribution guards and normal Edit. Put actual
contact information and notes in the main card, actual related contacts in an
approximately304px aside; omit the aside when absent. Existing work summaries
remain provider-backed; no fake finance summary. A contact opens normally and
Back retains context. Do not replace the native revision-checked form with a
second persistence implementation.

Restyle small create dialog, organization sheet and full create page as one
family: title, close, padded body, bottom actions, validation, busy/error/dirty
state. Preserve full-page creation for complex inputs and nested contact
creation/return. Exercise save, discard/keep draft, stale revision, required
fields and viewer denial. A field failure must retain input and focus the
invalid control. Keep current RecordTabs keyboard/leave behavior.

### 5. Real consumer and packaging order

Core47 and its bounded installed correction48 followed the exact Partners11
maintenance route. Implement private Partners12 next: registered shared
context, declared native menu groups/icons, useful directory columns and count,
precise create labels and RecordHeader/Layout adoption. Minimum supported core
is48 for the corrected supported cohort; native/plugin identity and deterministic archive advance legitimately.
App data/service/security/schema remain unchanged unless an observed workflow
requires a separately recorded correction.

Build the app-enabled candidate from that exact source and admit/stage/plan/
review/register/ack/apply the app upgrade separately. Do not mix new app bytes
into a core-upgrade operation that requires unchanged archives. Final empty-core
qualification uses the current eight-addon candidate through the ordinary
maintenance path; no live source/assets injection, reader guard relaxation or
old operation replay. Keep all checkpoints, failed diagnostics and prior images.

## Installed Partners12 checkpoint and next coherent refinement

16November: normal app-only operation7a58d87e completed/config9 on exact core48.
Image f6294067 retains all eight framework manifests, core bytes and Python lock.
Archive404f66d1 is Partners0.1.12/native19.0.0.1.12; curated admission retains the
old archive. The metadata producer's scoped workspace policy-generation+1 is
explicitly checked; six other captured tables were equal after upgrade.

Installed checks cover actual14/1/13 scoped counts, declared groups/create labels,
shared single record heading and304px aside, organization Edit/Cancel, a linked
person reader, dark1440 and390 wrapping. One journaled native contact creation
adds Meridian Review Contact/revision1 to Acme and one minimal created event.
Original14 partner/event rows and five other captured tables remain exact;
14protected target hashes, five private heads and4049source inputs remain exact.
Fresh navigation shows15/2/13. No event delivery, final accessibility or full
phase2 acceptance claim. Raw evidence is under
`.local/meridian-phase2-partners012-browser-01/`; original refusal traces remain.

The actual workflow found material gaps. Complete this batch before broader
phase2 qualification; avoid an image cycle for each cosmetic property:

1. Namespace native field DOM identities per FormRenderer instance, binding
   both labels and inputs while retaining arch field IDs/record keys. Cover
   explicit labels, generated group labels, settings and autofocus. Two nested
   forms must have independent label targets and one accessible field name.
   The current compiled field ID is reused globally and produces Name Name.
2. On native required-field save refusal, move focus to the first invalid,
   visible editable control inside the originating form after rendering. Set
   meaningful invalid semantics from real validation; preserve entered input,
   dirty state, refusal and uncertain-save/no-replay safeguards. Background or
   destroyed forms must not steal focus. Test dialog, sheet and full-page paths.
3. Resolve legal manifest icon atoms such as building_2 to existing pinned
   building-2 glyphs generically. Preserve aliases, fallback, exact asset source
   and malicious/unknown refusal; no protocol/schema relaxation or app IDs.
4. Bound only command-palette narrow height to useful content and viewport,
   retaining scroll/focus/close. Do not change creation dialog fullscreen rules.
5. Use actual reference record-card role (popover surface250, not card241),
   approximately10x16 header padding and13.5px title; retain justified roomier
   content and shared theme roles. Compare actual light/dark/narrow cards and
   header hierarchy before finalizing. No finance/owner/provider fiction.
6. Restore the old native pager's useful page-size capability through the shared
   footer and existing onUpdate({offset,limit}) owner. Audit the actual list
   pager path first. Opt in top-level lists, keep embedded/group behavior,
   current nonstandard limits, unknown totals, dirty-save veto and errors.
   Bounded meaningful options can prove two real server pages using15records;
   do not change limits merely to manufacture qualification.

Add production/component/compiler regressions reproducing the observed failures
and refusal/cleanup cases; use actual Owl for label/save integration. Run the
smallest affected checks, native asset closure/identity/freeze and template
compilation. This is source proof until normal installed qualification.

Order: implement/build core49 against unchanged exact Partners12, normal reviewed
core maintenance, then independent private Partners13 save-count correction.
Its existing FormController.onRecordSaved(record,changes) callback runs after
successful native saves, including compact RecordCreateDialog record.save;
use an app-owned scoped refresh event and normal fresh count queries. Do not
emit success on refusal/no-change or couple generic core to a Partners model.
Exercise late response/workspace switch/disposal and all creation surfaces.

Finally repeat the real invalid/create/contact/navigation counts, two-page
sort/filter/selection/columns and visual comparison. Preserve the original15
rows and event identities except specifically journaled workflow writes.
Current empty-core, viewer/authority loss, RTL, true200%, motion and contrast
remain required before phase2 exit. No additional full canonical run now;
phase5 owns the final frozen-source canonical run. Rough phase2 progress45%
is implementation/workflow progress only; milestones remain1/5.

## Core49/50 installed refinement results

Source49 e01dd3a5417 built64a2fc1e/14layers3765files with exact Partners12.
Normal ebf8a610 maintenance completed/config10/all7tablesequal. Actual table
size10 yields two disjoint server-backed pages10+5/15unique, working Next and
Previous. First native form render FAILED: uniqueId was imported from strings,
where it is not exported. Preserved original browser trace and screenshot;
the earlier fake helper had hidden this import boundary, so49 forms were not
accepted. Source50 changes only two real utils/functions imports plus three
identities. Permanent test resolves both declared actual modules/exports, and
the actual-helper compiler/form witness covers all label paths and validation.
140Node/29Python,27Owl templates/seven composition/eight form checks and freeze
122files/11rows pass. This correction does not erase the initial failed result.

Normal new55d66fc4 operation completed147.187s/config11/imagebcfa3746/core50.
App12 archive404f66d1 and all authority/business fields remain exact. Installed:

- One real Name/Email/Phone label per nested control, no duplicate document IDs.
  Required blank-name save refusal focuses Name with aria-invalid=true; Cancel
  closes without creating data. Native ordinary Edit/Cancel retains fields.
- Card surfaces actual250light/30dark and10x16header/13.5px titles match measured
  reference roles. Main20px content remains deliberately roomier; real contact
  aside304px remains useful and stacks on390 without document x-overflow.
- Narrow390x844 palette is374x355 atx8/y80, footer ends435, no screen-height
  blank panel; actual close works. Dark390 and1440 record layouts inspected.
- Light restored, both temporary viewport overrides cleared; reference39/live36/
  empty40/user38 retained. No actual200%/RTL/fullcontrast claim from these views.

Read-only final seven-table snapshot equals after-maintenance baseline:15partner/
15outbox/jobs0;14protected targets/fiveprivate heads/4049source inputs exact.
Evidence `.local/meridian-phase2-browser050-01/`;49 failure/paging evidence in
its separate049 directory. No successful business save, retry or cleanup here.

New actual visual finding: the native control-panel divider remains literal
rgb222/226/230 in dark, while shared record borders already use neutral alpha.
Audit its source and map that native border to the shared line token in the
next coherent shared refinement, retaining native geometry. Do not mark full
dark coherence passed. Private13 post-save counts still pending; do not hide
staleness with optimistic counts. Native save callback and advisory app-owned
refresh must re-read current scoped counts, including cancellation/denial.
Full phase2 matrix/current-empty and phases3-5 remain; rough50%, milestones1/5.

## Next source checkpoint: shared divider and app-owned refresh

The observed dark header defect comes from ControlPanel's existing
--ControlPanel-border-bottom hook falling back to a literal compiled Bootstrap
border. Core51 binds that existing hook to 1px solid var(--mp-ui-line) in the
shared native bridge; only that CSS declaration and three identities change.
Ten affected identity/compatibility checks and unchanged freeze pass. Verify
actual dark/light native borders after ordinary exact-Partners12 maintenance;
no new theme mechanism or geometry change.

Only after that core-only candidate is built/installed, private Partners13 will
add a small app-owned advisory change event, consumed with existing useBus.
Native onRecordSaved(record,changes) runs only after a successful changed save;
preserve super's arguments/result/error. Native archive/unarchive bypasses that
hook, so wrap the existing app Record subclass public methods, await super and
preserve result/refusal/error. No replacement writes, private core hooks or new
server events. Publisher validates the current workspace, sends no record or
count data, and cannot turn a committed native save into a failure if a hint
listener fails. Disposed/foreign workspace events do not refresh another scope.
Consumer uses its existing fresh context/ORM counts, cancellation/timeout/
late-denial logic, never optimistic arithmetic. Other-tab activity remains
fresh on normal focus/navigation; this is not a real-time subscription promise.

Tests execute actual app wrappers and context consumer with fake external
boundaries: successful save/create/archive/unarchive hints; native refusal/
throw/changed root/workspace no hint; hint failure preserves native outcome;
foreign event ignored; matching event invokes context+counts; late success after
newer denial/disposal cannot revive counts. Assemble/validate deterministic
successor archive with unchanged model/service/schema/security, then normal
app-only build/admission/review/upgrade. Real UI proof should save one explicitly
journaled owned contact and confirm counts refresh without navigation; archive/
unarchive that owned contact through ordinary revision-checked actions if
available, preserving original14 fixtures and unrelated authority. Keep native
error/dirty/uncertainty handling. Follow with remaining full phase2 exit matrix.

## Collection-state audit and batched delivery adjustment

Installed50 read-only native sorting/search/People filtering/zero-result/optional
Revision-column/one-row selection work. Actual selection still renders legacy
blue/cyan Bootstrap state, hides the query controls, exposes an unlabeled Odoo
clear glyph, and its legacy narrow Sass floats selection over the shell. The
reference keeps query and selection as separate stacked rows, neutral selection
and a clear labeled control. These details fit and must carry over.

Core51 candidate9805226c was built/audited but never staged or deployed. Hold
that rollout and batch these source-backed findings into52, preserving the51
candidate/receipts. Use the existing SelectionBox/root model; give it pinned
Icon geometry and Clear selection accessible label/status semantics, keep its
native domain/count/clear callbacks. Keep search available while selected,
respect explicit layoutActions=false, place the native selection slot below
the query inside the same collection frame, and remove only the old mobile
fixed/obscured-shell positioning. Remove bootstrap table-info from selected rows
and bind existing o_data_row_selected to a shared neutral selection token;
retain editing/decorations/keyboard/query/permission behavior. Actual component
and native producer tests plus mounted ControlPanel/SelectionBox witnesses must
prove the new composition and clear/domain callbacks. Deliver one normal52
maintenance from current50, exact Partners12; no51apply or old operation replay.
Then continue app13 and the remaining installed phase2 checks.

## Installed52 and private13 source checkpoint

Normal0fa663fb core50->52 maintenance completed/config12/imagec30e9e63; seven
captured tables unchanged. No51operation was proposed/run. Actual selected rows
are237light/46dark with no table-info class; query stays mounted above a neutral
selection row. Clear selection invokes ordinary native state, pinned SVG and
useful label. At390selection position isstatic, shellopacity1, search available
and no document overflow. Dark native header border now rgba102/102/102/.2.
All7tables/14protectedtargets/fiveprivateheads/4049inputs exact afterward.

Private13 source follows the fresh plan: tiny app-owned event helper, real
useBus listener, actual native saved hook and public archive/unarchive wrappers.
Current-workspace hint has no record/count data; consumer performs original
fresh authorization/context and bounded native counts. Super results/refusals/
errors preserved; listener failure cannot convert committed persistence into a
failure. All model/service/schema/security/backend bytes unchanged. Existing
minimum API core>=0.2.48 unchanged; no broad combination/support claim.
38Node8Python cases,17actual Owl templates/ten mounted scenarios pass, including
actual app saved/archive/unarchive -> real EventBus/useBus -> context/counts
and unmount detachment. First private test still expected old hidden-query
behavior; corrected to deliberate52 contract with explicit author-hidden case,
original failure retained. Python evidence process Unicode printing corrected
locally, no global interpreter change. Deterministic archive0.1.13/native13
f4169a9a/41308B author/operator recipes equal, ArtifactValidator accepted only in
memory; admission/installed proof still pending. Rough phase2 implementation/
workflow60%, milestones1/5. All later phase2 matrix and phases3-5 remain.

## Installed13 count-freshness result and remaining navigation audit

Normal b096f593 app-only upgrade completed/config13/image7739288a on exact
core52/8framework manifests/Python lock. Curated admission3->4 adds onlyf4169a9a,
retains old11/12; catalog2->3, OS policy unchanged. Metadata producer's two target
workspace policy_generation+1 explicitly checked; all other captured data exact.

One journaled native nested contact create (Meridian Refresh Contact, synthetic
example.invalid email, parentAcme/workspaceA) produces raw16/public65b5f5f3...
revision1 and one minimal created event. Counts become16/3/13 while remaining
on Acme. Native confirmed Archive of this exact owned record produces revision2/
activefalse/count15/2/13; native Unarchive produces revision3/activetrue/count16/
3/13, both without navigation. Original15 partners/events and five other tables
remain exact. Current16partners/18pending events/jobs0; new event sequence1/2/3
kinds created/archived/updated, exact actor/workspace/site/installation/current
release, no payload contact data and no delivery claim.14protected targets/five
private heads/4050source inputs exact. The first private archive verifier guessed
updated; raw data retained, actual unchanged producer verified, fresh read equals
retained snapshot and verification-only continuation passes before Unarchive.
No archive retry, metadata normalization or source/runtime fix was needed.

Actual return through the organization Field link appends Acme after the contact
instead of reusing the parent, giving redundant history-like breadcrumbs. Keep
native leave/scope/runtime guards and ordinary history, but audit existing
restore and stackPosition APIs for a reusable related-record return pattern.
Do not deduplicate by text or parse/guess app-specific URLs in generic core.
Current public action service already supports replaceCurrentAction and
replacePreviousAction; establish exact parent identity/scope before selecting
one, or use existing restore with a verified ancestor. Fresh detailed plan at
next implementation will bind its producer/consumer behavior and denial tests.

Native CogMenu still renders dynamic item.icon and single print using font i;
ActionMenus already uses shared Icon and CogMenu inherits its components. Carry
fitting pinned geometry/accessible labels into this renderer rather than a new
icon system. Unknown names retain safe fallback. Include actual native Archive/
Unarchive/Duplicate menu and nested/optional print states in the next batch.
These are material remaining fidelity findings, not accepted intentional gaps.
Full creation-sheet/page/conflict/viewer/provider/RTL/actual200%/motion/current-
empty and phases3-5 remain. Rough phase2 implementation/workflow70%, milestone1/5.

## Current core53 navigation batch - implementation plan

Keep reference39 open next to installed18740/config13. Use the existing pinned
Icon in both remaining CogMenu paths (single print and ordinary dynamic items).
Map legacy unarchive to the existing archive geometry; labels continue to carry
the distinct action meaning. No callbacks, eligibility or confirmation changes.

Related many2one links already obtain a fresh server get_formview_action. For
ordinary same-page opens only, let that producer request an existing-record
preference from the native action service. Match a real inactive form ancestor
by exact model, effective exported record ID, form view selection and complete
effective context (including user context). Only a plain single-form/current
action qualifies; unusual action properties, explicit stack/props/leave options,
dialogs/new windows, missing IDs, virtual controllers and mismatches use the
ordinary action path. No label/URL matching, private app keys or context-key
exceptions. Restore through the existing native restore API, which performs
the normal leave guard and reconstructs the form; current server reads still
authorize the destination. This preference is navigation presentation, never
authorization or a cross-page/workspace operation.

Prove the actual helper, many2one producer and action-service doAction/restore
flow: parent reuse, nearest ancestor, exported-ID precedence, missing/false IDs,
different model/context/view, custom actions/options, new-tab/dialog behavior,
declined/failed leave and fresh action-load failure. Compile/mount actual CogMenu
with pinned Icon for dynamic, absent-icon and single/multiple print paths.
Run affected shared/native/creation/identity tests, form/composition witnesses
and unchanged freeze. Advance core/web identities together to53, record source
provenance, commit, then build with exact Partners13 and perform one normal
core-maintenance operation from config13. Never replay any previous wrapper.
Installed exit for this batch: glyph-free Archive/Duplicate labels, related
organization return reuses the parent, Back and modified links remain native,
dirty cancellation preserves the current draft, data/authority/protected-target
snapshots remain exact. If context/view differs, an ordinary new action is an
intentional fallback rather than silently reusing an incompatible reader.

The remaining phase2 creation/security/RTL/zoom/motion/current-empty checklist
and phases3-5 remain required. Source tests alone do not accept this batch.

### Core53 installed result and next findings

Source9e0048a4c39 built once in28.860s as7a3310a3,14layers/3767project files,
4051source inputs; exact Partners13/f416 archive unchanged. The eight expected
curated source deltas match the reviewed batch. Normal reviewed core maintenance
85328ff0/hash1c7083fd completed once in179.000s/config14; actual native changes
are core52->53 and web52->53, no migrations/declaration/permission/trust changes.
All seven captured tables remain exact after rollout and browser section:
16partners/18pending events/jobs0;14protected targets/five private heads exact.
Evidence: `.local/meridian-phase2-source053-01/`, build053-01, rollout053-01 and
browser053-01. Previous operations and their receipts remain terminal/retained.

Actual fresh Directory->Acme->contact16->Organization returns to the existing
Acme with one breadcrumb level and original1/16 pager. Native browser Back
returns to contact16. Actual CogMenu has exact Duplicate/Archive accessible
labels, one decorative pinned SVG each and zero font i nodes. No new console
errors. Reference/live1440x900 light pairs retained; temporary metrics cleared
and reference39 remains open continuously. This accepts the bounded plain-link/
menu result, not the complete phase or every action/context/view combination.

Two observations remain explicitly open. Ctrl-click of the readonly many2one
anchor leaves the original contact open but its hardcoded /odoo/model/id href
omits the pinned workspace; the new tab safely shows Choose workspace instead
of the organization. Existing behavior is preserved, not desirable final UX.
The immediate fill-empty-Name->breadcrumb attempt lacked an intervening settled
draft observation and opened the parent; do not claim installed leave refusal.
No successful save occurred and all data is exact. Preserve its draft intent/
unproven receipt. Next one coherent navigation/creation batch must inspect the
existing router locked-key/URL and custom-click seams and then test settled
pending-input/invalid-leave behavior through the real form owner. No guessed
workspace strings, new scope authority, arbitrary browser delays or leave-guard
waivers. Complete sheet/page/conflict/viewer/RTL/actual200%/motion/current-empty
gates afterwards. Phase2 rough70% remains unaccepted; milestones1/5, Pages next.

### Core54 scoped-link and pending-draft plan

Previous turn is progress: core53 changed installed authoritative state and
proved plain parent reuse/menu/Back while exposing two next-action findings.
Current root5f52619beab is clean, populatedconfig14/core53/Partners13, no live op.

Use the existing router serializer with an optional inheritLockedKeys flag.
Default serialization stays pure/unchanged; opted link generation merges only
the current router's locked keys before supplied destination state. The router
already owns debug/lang and the scoped WebClient registers workspace; generic
views must not parse workspace or copy arbitrary current action/query keys.
Many2One.linkHref uses this serializer for its model/record. Native breadcrumb
href and action-service new-window serialization opt in as well. Preserve the
anchor's native modifier/copy/context-menu behavior and ordinary fresh form
action/ancestor path; no custom browser opener, new route store or authority.
Test dotless model paths, URL encoding, zero/unknown locks, explicit destination
values, default serialization, no input mutation and no unrelated route leakage.
Execute actual many2one/action-service URL producer paths against the real router.

FormController.beforeLeave must ask the existing root.isDirty() to flush field
NEED_LOCAL_CHANGES before deciding whether to save. Invalid parsed fields also
block leaving via the same native save/validation path. Preserve forceLeave's
explicit discard behavior, preventAutoSave creation ownership, normal save error
handling and result. Creation dialog close must not silently discard an invalid
parsed field whose model data/dirty flag did not change; use existing isValid and
the existing discard-confirmation flow. No DB writes from validation/no bypass.
Prove actual input hook + EventBus + record isDirty + model _askChanges -> native
leave together, including a pending required-empty value and parser refusal.
Keep blank untouched creation dismissible, normal autosave/error semantics and
explicit forceLeave behavior; retain uncertainty/exclusive-close guarantees.

Advance core/web identities54 after these coherent shipped changes. Affected
native/router/form/create/composition tests and freeze must pass, then one fresh
build with exact Partners13 and normal config14->15 maintenance, no replay.
Installed checks: Ctrl/middle/copyable record and breadcrumb href retain workspace
and render the exact authorized destination; original tab stays unchanged. A
fresh observed empty-required draft refuses parent navigation, retains focus/
draft, then explicit Cancel restores without data/event mutation. Complete
remaining sheet/page/conflict/viewer/responsive/current-empty gates afterwards;
phase2 remains open until the full exit checklist is proved.

### Core54 installed creation, conflict and viewer results

Source0db4b7dcc58 built once38.796s/imagec3c09486,14layers/3767files,4051inputs;
only the eight reviewed source paths differ from53, exact Partners13/f416.
Normal reviewed06522669/hash3d2dd1b3 completed179.313s/config15. Seven captured
tables match before/after maintenance. Real Ctrl-click now opens Acme in A and
leaves the original contact unchanged. The bare standalone model route has no
application context sidebar; retain this navigation-composition finding rather
than claiming every deep link is reference-equivalent. Breadcrumb hrefs retain
the same locked scope. New temporary43 was closed exactly.

Observed required-empty contact16 draft blocks parent navigation, shows Check
fields, aria-invalid=true and focuses Name. Explicit Discard restores its saved
reader; no data/event effect. This is the installed successor proof for the
earlier unproven53 attempt. No settled parse-invalid installed test is claimed;
the actual input-hook/model/source refusal tests retain their narrower scope.
Read-only after-browser54 confirms all7tables/16contacts18events/jobs0 exact.

The exclusive creation054 workflow intent then authorizes exactly two native
creates and one update on only the new person. Organization sheet creates
Meridian Workshop/raw17/public9f25d3a3... revision1, after Close->Keep editing
retains all three inputs. Full-page create makes Meridian Page Contact/raw18/
public3d2b321a... revision1 with real organization selection/email/phone/notes.
Normal single notes edit saves revision2. A second native editor loaded before
the winner remains pristine until that commit, then its one stale save is
refused with the native changed-state message and preserves its unsaved text.
No stale write/event occurs. Discard restores the last loaded local snapshot;
the message directs discard/reopen, and an explicit clean reopen shows the
winning notes. Keep this distinction clear: Discard is not a latest-state read.
No automatic merge/refresh or universal live-record freshness is claimed.

Current18partners/21pending events/jobs0. Original16 rows/original18 events are
exact; new events are created(org17/seq1), created(person18/seq1), updated(person18/
seq2), exact operator/workspace/current release. Current org17 rev1 and person18
rev2; all five other captured tables exact. Final read-only check after viewer
roundtrip matches the complete post-conflict snapshot.14protected targets/five
private heads/4051inputs exact. No prior native or fixture phase replay.

Existing Alice/B viewer has zero records/counts and no create action. Opening
the known A contact through B gives Page unavailable, with no foreign name or
organization shown. Normal operator/A sign-in restored; user38 was not reloaded.
Temporary concurrent/viewer tabs44/45 closed, reference39 continuously open.
Normal login chooser/session bookkeeping is outside the seven-table equality
claim. Prototype create was inspected without saving or changing its fixtures.

Evidence: `.local/meridian-phase2-source054-01/`, build054-01, rollout054-01,
browser054-01 and creation054-01. First attempted pristine-label Done lookup
found no node after the form became dirty; observed Save changes was invoked
once, with one verified winning update. No save retry. Natural viewports kept;
the current-origin native200% check is pending the requested manual setting.
Rough phase2 implementation/workflow80%; milestone1/5, phase2 still unaccepted.
Next finish current empty-core counterpart, remaining RTL/motion/theme/zoom and
navigation/provider-availability comparisons; settle material fidelity findings
before phase3's fresh Pages implementation plan. Do not rerun terminal scripts.

### Current empty-core counterpart execution plan

Previous turn is progress: core54 source/install plus real create/conflict/viewer
evidence changed authoritative state. Current root16a2e644370 is clean; no build
or native operation is live. Populated18740/config15 remains protected throughout
this empty-only sequence. Empty18741 is the existing owned release5895c8c78f02,
site80faf340-a9bf-44f1-9c80-6e51e12b4494/config1/core45, never rebootstrap it.

Build one clean eight-addon54 image with deploy/distribution-r1-clean-probe.json
from the current committed source. New absent evidence/output roots; normal
build_candidate G7 route, no dependency-base/reproduction or app admission. Bind
all curated source hashes, Python/Node/RTL locks, exact eight manifests and zero
artifacts. Audit every final layer/rootfs against the inventory; keep protected
target/private-head hashes unchanged. Compare every common runtime file to the
populated54 candidate: only the absent Partners addon/archive/inventory differ.

Use the actual empty target, trust, catalog and OperatorStore. Read observer and
nine fixed tables: installation, feature, grant, binding, jobs, outbox, principal,
membership and workspace. Assert zero applications/features/grants/bindings/jobs/
events; preserve all authority/workspace rows exactly. Existing core-upgrade
producer and test_core_upgrade prove empty targets=[] is supported with real
site scope, backup/destructive/trust/restart semantics; it is not a no-op or a
relaxation when apps are present. New nomination is only core_upgrade/targets[].
Stage, prepare, inspect exact hash/native version deltas/site scope/plugins[],
then normal register/exact-hash approve with trust+destructive only/apply once.
Keep all old images/checkpoints/workers and source DB; no blind retry/recovery.

Postconditions: config2/core54/eight installed modules/zero apps with exact nine
captured tables and current published lock; catalog/trust unchanged. Populated15
and all other protected targets/private heads/source hashes remain exact. Reload
only owned empty tab40, verify no-app guidance, app/account/jobs navigation,
light/dark/narrow and no stale app context. Then finish populated RTL/motion/theme/
native zoom/availability comparisons and critique the remaining navigation/
conflict UX boundaries. Native200 manual setting is pending, not assumed from
viewport emulation; independent work continues. Phase2 exit still unproven.

### Current empty54 result and native RTL fixture plan

The one eight-addon build succeeded30.906s/image607bcf0b. Its private wrapper
stopped afterwards because empty inventories intentionally omit artifacts; actual
producer condition at build_distribution.py:118 proves that shape. Original
failure retained. Verification-only continuation freshly matches the image to
the saved observation/source map and populated54:3744 common core files exact,
only19 Partners files plus its archive absent.14layers/3747project files/4028
inputs, eight exact native manifests, zero artifacts. No rebuild or record rewrite.

Normal zero-plugin/site-scoped b8a4cb4b/hash75049158 completed153.672s/config2.
Supplemental private path review initially omitted the accepted47 icon-metadata
change in mp_core/navigation.py. A multi-statement PowerShell command continued
to the authorized normal maintenance wrapper despite Python exit1. Preserve the
failure; do not call it a passed check. Subsequent exact source review confirms
only icon metadata after unchanged permission filtering, bytes identical to
b8820e7fb7d; all53 observed image deltas equal the plan. Independent executor/
source/image/hash/approval guards remained active, no replay or bypass. Future
dependent mutation commands must run under explicit subprocess check=True or
an equivalent enforced exit check, not an unchecked shell statement sequence.

Actual app-free54 home/chooser have no application entries; core jobs opens its
intended scoped new tab with an empty list. The first source-tab-only observation
missed the new tab; retained finding plus verified46 destination, no second click.
Dark empty text contrast is13.98/15.71 on measured flat backgrounds; actual390x844
has zero horizontal overflow; reduced-motion media gives zero-duration rail
controls with working menu. Temporary metrics/media cleared, light restored,
46 closed. Fresh nine-table snapshot exact, zero app state/eight modules; protected
populated18/21 and14target/fivehead/4028source hashes exact. Evidence build-empty054,
rollout-empty054 and browser-empty054 directories under .local/. Current both
review sites use54, populatedconfig15/Partners13 and emptyconfig2/no apps.

Populated Preferences currently offers only English. For the real RTL gate, use
the already-qualified normal native API route from ui-final-language.py, adapted
to current18740/config15/current release and current protected hashes. Authenticate
the existing native admin into an isolated cookie jar (no browser-session change),
obtain normal client-release token, read actual ar_001 ID/active/direction and
operator5 language/timezone. Require exactly one inactive RTL locale; write a
durable intent before creating base.language.install with overwrite=False, call
its normal lang_install once, verify active and original operator profile exact.
No module install/update, direct SQL/native shell, permission/grant/role change,
new credentials, translation overwrite or alternative refused route. Any error
stops/reconciles original receipts; no blind wizard/activation retry. Keep the
enabled Arabic locale as a test fixture, restore operator English/timezone after
normal UI preference checks, and recheck all application/authority tables/pins.
Use actual Arabic preference to test RTL directory/reader/create draft/narrow,
both themes and mixed identifiers; no DOM/style direction injection. Native200
manual check remains pending while this independent work proceeds. Phase2 exit
and later Pages/adoption/final qualification remain unproven.

### Actual RTL54 findings and next correction scope

Existing ar_001/id3 activated exactly once with overwrite=False through normal
authenticated base.language.install in an isolated admin cookie jar. No browser
session, roles, grants, native modules or business rows changed. Operator5 then
selected Arabic through My Preferences, producing actual html lang=ar-001/dir=rtl.
Rail56/context264 mirror correctly; record title aligns right with Latin auto
direction, reader email/phone are LTR+isolate. Native RTL directory and dark
directory render. Actual390x844 create is fullscreen with reachable footer786..844
and no horizontal overflow. Arabic/mixed text existed only in an unsaved draft,
closed through explicit Discard draft, never Create.

Do not accept the complete RTL gate yet: compact-create plain email/phone Char
fields inherit RTL, visibly reversing the phone groups (+1 555 0199). The full
reader/form already has the existing shared mp-identifier role; compact form
omitted it. English fallback count/description/footer text also needs shared
isolation so RTL does not reverse numeric placement/punctuation. This is a
presentation-consumer gap, not a model/capability/API limitation or a reason to
infer domain semantics from field names in generic core. Apps declare semantic
widgets/roles; arbitrary Char fields remain arbitrary. New app strings are not
fully Arabic-translated; these checks prove direction/layout, not complete copy.

Normal Preferences restored exact operator en_US/Asia-Riyadh and light; metrics
cleared. verify-restored checks all ten original captured tables exactly, current
18contacts/21events/jobs0, protected target/head/source hashes exact. Arabic remains
an enabled test locale intentionally. RTL API script phases are terminal; no
wizard/profile replay. Two private style probes assumed list heading was h1;
native list uses div role=heading/level1. Correct semantic-role probe succeeds;
neither failed read changed UI/data or indicates a product rendering error.
Evidence `.local/meridian-phase2-rtl054-01/`; source/protected guards retained.

Next one coherent bidi correction: inspect actual shared ContextNav/footer and
native plain collection-description/meta templates, reuse semantic bdi/auto-dir
isolation without per-app names/CSS direction injection. Private Partners compact
form reuses mp-identifier for email/phone, like its full form. No model/schema/
service/security or localization-policy expansion. Shipped core bytes require
successor core/web identities55; private view bytes require Partners14/archive.
First normal core55 operation keeps exact current Partners13; only then separate
normal14 archive admission/app upgrade, with exact old archives retained and
normal scoped metadata generations accounted for. Refresh empty core to the
same final core afterwards. Use actual compiled consumers and installed Arabic
dialog/sheet/reader/footer proof, restoring English/profile/appearance again.
Fresh source audit and exact implementation/test plan precede those changes.
Rough phase2 implementation/workflow85%, milestone1/5; phase2 remains unaccepted.
Native200 manual setting still pending; other corrections proceed independently.

### Bidi correction implementation plan after source audit

Current root2ec9a78a619 and private Partners13 are clean; no operation is live.
The previous turn is progress: both sites upgraded54 and real Arabic layout
revealed specific consumer defects, with English/profile/data restored.

Actual ContextNav.Label already uses bdi. Its footer is an arbitrary author slot,
not a text prop: do not force direction on that whole slot. Partners owns its
loading/error/summary strings there and must isolate each string with bdi. Its
compact native form must give email/phone the same existing mp-identifier class
as the full form. Keep arbitrary Char semantics generic; no field-name heuristic.

Core owns the plain description/meta strings in native ControlPanel and the
title/eyebrow/subtitle strings in shared PageHeader. Wrap those escaped strings
with bdi while keeping their block alignment/layout/count and slots unchanged.
This follows the existing ContextNav.Label pattern, works for either first-strong
direction and prevents English fallback numbers/punctuation from reordering in
Arabic UI. No CSS direction forcing, new component API, policy/model/schema/
permission/transport changes or typography redesign in this batch.

Prove actual templates with pinned Owl: shared PageHeader and native Layout/
ControlPanel render escaped isolated strings, counts and callbacks unchanged;
keep native form/compiler/creation/selection/navigation witnesses and freeze.
Core/web identities55, normal core build/maintenance with exact Partners13 first.
Only after that build boundary, change/commit private Partners14 view/footer and
identities, assemble/verify exact new archive, normal admission/app upgrade.
Source/profile/old archives/business tables remain bound. Refresh app-free core
to55 separately with zero plugin targets. Do not batch changed app bytes into
core maintenance or relabel an existing immutable candidate/archive.

Installed proof: already-enabled real Arabic (no old wizard replay), both themes,
compact dialog/sheet email/phone LTR-isolated with unchanged values, footer/meta
English and Arabic strings retain natural order, no native creation/save retry.
Use unsaved drafts then explicit discard; compare all original18contacts21events/
authority, account language/timezone, private heads, target hashes and source
inputs. Restore English/light/natural viewport; native200 manual gate remains
pending. Phase2 remains open until material findings and its full checklist pass.

### Core55 installed; Partners14 packaging next

ONE core55 build28.484s/4f2cd5f1 passed14-layer/3767-file/4051-input audit,
with exact private13/f416 archive. Normal d1de1a53/hash3d927686 completed once
on18740/config16; core/web55, all ten captured business/installation/feature/
binding/authority tables byte-exact,18partners21events/jobs0. Source delta is
exactly the two XML templates and three identities; services/Python/app pins
unchanged. No installed bidi acceptance until the private compact consumer is
updated and real Arabic is checked. Reference39 is open, visible and retained.

Private Partners14 changes only compact email/phone to the existing identifier
role, three owned footer strings to bdi, and two version identities. No backend,
model/schema/service/permission changes. Existing38Node/8Python source cases and
17actual Owl templates/ten mounted scenarios pass; deterministic author/operator
archive41315bytes/f0d5b157 is locally validated, not admitted or installed yet.
Keep the old f416 archive. Build/app-only normal upgrade after this checkpoint,
then current Arabic/English/theme/data review and final app-free counterpart.

### Installed55/14 bidi review and remaining shared range finding

Private14/bea94df6/f0d5b157 is now admitted and installed once by63ce2e98/hash
dc687ca1,154.468s/config17/image84233740. Core55 manifests/bytes/Python lock exact;
normal metadata increments each target workspace policy generation once, with
all other captured business/authority fields retained. Current18contacts21events,
jobs0. Old13 archive/images and checkpoints retained. Supplemental read-only
review initially asked for nonexistent release-lock core_inventory (producer has
whole-image core_inventory_digest); retained failure, then verified actual build
core-file/manifests and Python equality before separate apply. No failed mutation.

Real already-enabled Arabic (no language wizard) now shows phone+1 5550199 in
correct order, email LTR and Arabic/mixed name natural in light compact dialog,
390x844 full-screen form and dark organization sheet. Shared description/meta
and private footer text are LTR-isolated inside mirrored RTL layout. Narrow form
has document width390 and reachable footer786..844. Both unsaved drafts were
explicitly discarded; no create/save/business call. Operator en_US/Asia-Riyadh/
light restored, metrics cleared, all ten tables exact after UI. Reference39 stays
open/visible and retained alongside live36; empty40/human38 untouched.

A remaining real finding is visible in the captures: English fallback pagination
range still inherits RTL and reads visually as reordered words/range. Actual
status span has unicode-bidi normal. Source audit identifies plain t-esc on both
TablePagination and RecordNavigation status spans. NEXT: inspect their range
producer/compact-label semantics, isolate owned status text while preserving
outer live region/focus/aria, meaningful actual consumer proof, normal core
successor with exact app14, then final empty-core counterpart and installed RTL
pager recheck. Do not mark full RTL passed or build an intermediate empty55.
Native200 manual check remains pending; phase2/full goal stays active. Evidence
.local/meridian-phase2-rtl055-partners014-01 includes originals and finding JSON.

### Range isolation implementation plan (current55/14)

Source76995860c64 is clean, both prior core55/app14 operations terminal. Actual
Arabic capture shows English fallback collection range reversed because outer
status inherits RTL. TablePagination.range is already a translated plain string
for record/group/limited/empty/invalid cases. RecordNavigation.range is likewise
plain translated prose; compactRange returns either current/total numeric pair
or the ordinary fallback. Do not change producers, translations or paging math.

Keep both existing outer status spans (classes/role/live/tabindex and compact
aria-label) and insert escaped bdi children. Collection/record prose uses auto
first-strong direction. Only a valid, nonempty, in-bounds compact numeric pair
uses explicit LTR so current/total cannot exchange visual positions; compact
empty/invalid fallback stays auto. Error paragraphs isolate their owned text
inside existing alert blocks. No global CSS direction, new API, arrows reversal,
callback/count/filter/model/grant or native save/leave changes.

Three identities56; exact Partners14 remains unchanged through build/normal
core maintenance. Existing pager/native callbacks and actual pinned Owl
consumers prove nonempty/empty/group/limited/invalid/failure text, escaped error,
compact numeric/fallback direction, live region/focus and update callback. No
extra full host suite during this bounded change. Installed real Arabic checks
both page and record counters and current/total meaning; preserve all ten tables,
locale/profile/theme and protected targets. Build final empty56 only after the
core correction succeeds, then its normal zero-app upgrade/current shell check.
No intermediate empty55, no old operation/wizard replay, no app14 rebuild.

### Core56 installed on both cohorts

Normal761ae526/hash72fba5fa completed151.672s/config18 with exact app14 and all
10tables unchanged. Matching app-free imagefb81dc1b built28.563s,14layers3747
files, eight manifests/core files/Python exact versus populatedb7eb5967.
Normal b489ebfe/hasha815259e completed151.406s/config3 with zero targets;
all nine empty tables/trust/catalog retained. Final056 check confirms18contacts/
21events/jobs0 on populated and eight modules/zero application data on empty,
all protected targets/private heads/4051sourceinputs exact after browser work.

Actual Arabic paging shows1–10 then11–18 of18, numeric record1/10->2/10,
outer live labels and LTR-isolated content; dark/narrow record reachable. A full
reload honestly narrows record navigation to its one loaded ID. Empty launcher
and jobs are honest; job tab47 opened once/closed. Dark empty actual389x845 has
no document overflow. English/light/profile restored, all metric overrides clear.

New pair056 first captures failed CSS matching and are retained; corrected
1440x900 CSS measurements match shell56/context264. Native reference90/live110
remain different, so no pixel/nativezoom acceptance.26/34 title versus reference
24/30 and24px versus32px inset follow the signed-off roomier study. Current100%
onboth question pending; then actual200%. Phase2 remains unaccepted. The review
packet records remaining consumer/template breadth and phase3 overlap explicitly.

## Qualification and exit checklist

First source checkpoint: shared ContextNav/Badge/RecordHeader/RecordLayout and
their theme roles are implemented; native Shell now consumes ContextNav's
filtered menu-tree projection. Native neutral/decorated badge presentation uses
shared roles.45Node cases,22Python cases,122-file/11-row freeze and7actual Owl
templates/10fake-DOM mounted checks pass. A final handled-key guard was checked
with the seven affected ContextNav cases. No47image or installed47claim yet.
The asset-fence test initially supplied only historical file hashes; the
unchanged production guard correctly refused them, and the fixture now tests
all actual appends plus each missing hash. Two private jsdom realm/layout
fixture corrections are recorded, not presented as installed behavior.

Second coherent source checkpoint adds isolated rail pin/order preferences and
editor, profile identity/help, trusted optional context composition with normal
menu fallback, native declared page icons and bounded tone roles. Native list/
form create labels, collection metadata, readonly record-header slot forwarding
and a renderer-independent top-level footer share the ordinary controllers.
Measured neutral surfaces, card roles, dialog/popover/palette/toast presentation
and a reachable palette close/namespace controls complete the core source slice.
128affected Node cases and29Python cases pass;26actual Owl templates compile,
and seven mounted fake-DOM scenarios cover editor/default/empty/refusal/help,
failed optional context and actual FormView/Layout/ControlPanel slot forwarding.
Freeze remains122files/11rows. Evidence is
`.local/meridian-phase2-composition047-01/`; the private witness initially lacked
uniqueId and assigned a cross-realm object, corrected in its fake boundary.
This is source proof, not installed contrast, geometry or authority acceptance.

At that earlier checkpoint phase2 was roughly30%; milestones remained1/5.
Core48 was installed with Partners11 unchanged. The installed Partners12
checkpoint above supersedes that next action. Full two-page collection/record/create/error/
RTL/zoom/motion/contrast checks and the current empty-core counterpart remain.
No phase2 exit or wider app adoption is claimed.

1. Production-component/hook tests cover key validation, pin isolation/empty
   state/order/revocation/storage failure, native menu pruning, canceled/failed
   requests, modifier navigation, focus/disclosure and read/Edit/header fallback.
   Exercise actual component behavior, not only string-match assertions.
2. Affected shell/action/context/list/fields/dialog/record/create/asset and
   identity source checks, template compiler and unchanged contract freeze pass.
   Targeted iteration only; frozen-source canonical host run belongs to phase5.
3. Real installed organization/person, two or more directory pages, filter/clear/
   sort/selection/columns, reader/Edit/save/discard/conflict, small-dialog/sheet/
   full-create and nested creation. Use durable normal-path synthetic fixtures
   with per-write receipts and idempotency/reconciliation; retain original14.
4. Pair reference/live directory, selected/filter/menu states, record, create and
   error originals at1440x900 in both themes. Also1280,390, actual200%, RTL and
   reduced motion; record exact dimensions and limitations. Narrow/zoom create
   actions and footer remain reachable, with useful focus and no document-wide
   horizontal overflow. Preserve any user-selected preview zoom.
5. After each native operation/fixture/browser section, compare current business,
   grants/membership and protected targets with the appropriate baseline. Check
   current app/authority loss and empty core; no stale counters/provider labels.
6. Update ui-author-patterns.md with worked ContextNav/Badge/RecordHeader/Layout
   recipes and native opt-in/fallback contracts. A reader should implement the
   same quality using exports instead of copying Partners markup/CSS. Pages and
   existing-app adoption in phases3/4 provide the broader independent-consumer
   proof; do not claim it prematurely.

Exit requires installed proof and a visual critique closing material phase2
findings, not merely green source tests. Phase3's detailed authoring/editor/
access plan is now activated against current56 APIs while manual zoom and
remaining consumer-breadth checks stay open. This scheduling overlap uses the
real independent app to complete reuse evidence; it does not accept phase2 or
remove any final gate. See meridian-phase2-review.md and meridian-phase3-plan.md.
