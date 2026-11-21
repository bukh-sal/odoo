# Phase3 implementation checkpoint

> Phase record from November 2026. Use its requirements and observations for the matching item in [implementation status](implementation-status.md). Scheduling notes below describe the work at the time.

16 November 2026. Full Meridian goal remains active; milestones1/5. Phase2's
visual gates remain open. Core57 is installed on empty18741/config4; the populated
Partners review remains core56/config18. Pages014 is installed on owned18742; full phase3 remains unaccepted. The latest checkpoint below supersedes earlier next-action notes.

## P3.0 source implementation

[ADR0095](architecture-decisions/0095-current-resource-authority.md) records the
framework/app boundary. The core57 source checkpoint below was subsequently
packaged and installed on the empty cohort. It is not a populated sharing/recovery
qualification. The web module remains56 because its bytes did not change.

- New private `mp.resource.policy` and `mp.resource.grant` models contain generic
  authority metadata only. Ordinary native CRUD and cached field access refuse.
- `mp.resource.scoped` and private helpers enforce declared model/capability,
  current actor/workspace/installation/feature and existing application/technical
  ceilings. Query predicates run inside native search, before offset/limit/count;
  existing field/read-window hooks enforce direct/cached reads. No user SQL,
  fabricated scope, privileged ORM environment or application ID is introduced.
- Content mutations take a shared workspace lock and the same policy row lock
  as sharing CAS. Grant replacement retains tombstones. Current eligible service
  principals are not artificially excluded, but grants create no credentials and
  never widen a credential's actions. Pages can offer human sharing in its UI.
- Recovery reads fixed generic tables in the same readonly snapshot as native
  authority/authentication. Psql selects an absent-table alternative before SQL
  parsing. A partial schema, or absent tables on core57+, refuses.
- The existing checkpoint/authority proof now conditionally binds resource
  policies/grants. It preserves current revocations/defaults and grant tombstones
  over the checkpoint's content footprint. Current grants for retained resources
  can be restored; post-checkpoint resources/content are never fabricated.
  Stable identity/owner must match and policy revisions cannot move backwards.
  Changes at the same revision refuse. Completion and resume bind the proof;
  continuation source hashes include both new recovery and native-auth readers.
- Legacy pre-feature canonical authority/proof shape is unchanged. No old
  prepared review, checkpoint, dump, filestore or authentication overlay was
  rewritten/replayed.

## Evidence and limits

| Evidence | Result and scope |
| --- | --- |
| New helper/mixin tests |12 pass using actual current-scope resolver, WorkspaceScoped/core installation guards, native SQL wrapper, capability ceiling and new helper/mixin with fake native/SQL boundaries. Covers scope/feature/install/foreign/technical/forged carrier denial, current service credentials, query predicate placement, cached/direct reads, locks, CAS, subject/capability refusal and private authority models. Not an installed ORM/concurrency claim. |
| New resource recovery tests |14 pass: exact schema, identity/monotonic state, missing grants, new shares only for checkpoint resources, old schema, proof/source/resume bindings, fail-closed completion before registry/dispatch, fixed overlay and actual observer boundary. |
| Existing affected tests | Grant9, native-auth11, restore-dispatch19, continuation7, restored-release9, recovery8, optional-reference14, binary14, native-versions7 pass. |
| Clean packaging regression | Materialization6 and candidate build-boundary15 pass. Eight-addon/owned file closure and existing build route remain; no actual57 image/all-layer claim. |
| Contract freeze |122files/11rows pass; no wire/freeze revision. |
| Actual readonly old-core SQL | Empty18741/core56 observed4principals/6members/8native users; verified absent resource schema strips only the new observation wrapper. Target hash remains ef722b4f. Receipt `.local/meridian-phase3-old-authority057-01/result.json`. No DB write or restore. |

The bounded affected set totals145 passing tests; no full-host run. Receipts are
under `.local/meridian-phase3-source057-{01,02,03,04}/`;04 holds the final12 helper
checks after the private-field and current-service-credential cases. Initial helper harness lacked
a contextmanager and two native boundary shapes; those test-only setup errors
were corrected. The first isolated restore-dispatch invocation lacked the optional
tools import path; its failed receipt is retained. Corrected isolated imports
then passed. Its SQL fixture now supplies the actual explicit pre-feature schema
producer shape; no assertion was waived.

No Docker resource mutation, image build, apply, restore, application source edit,
dependency download, UI preference change or cleanup occurred in this checkpoint.
Populated18740/config18 and empty18741/config3 remain on core56. Reference39/48
remain visible; human38 is protected.

## Installed empty-core57 checkpoint

ONE clean build from ffae0af867569e0460d3d050cb1421a45c0ed08d completed in31.938s.
Image `sha256:d250951285e5b3c76a89c13068027348df712be81f77db2b69624e11a41de541`,
record be464864a54e,4031curated source inputs,14final layers/3750project files.
Runtime/all-layer audit verifies eight addons, zero application archives and
exactly the intended11file changes from empty56. No dependency/runtime relabel.
Receipt `.local/meridian-phase3-build-empty057-01/complete.json`.

Normal stage/plan/register/review/exact-hash approval/apply completed ONCE
for operation5da135fe-0263-49e3-bdff-f186714431e4, plan
`sha256:9c8235112790a645a6b364cb302eecdb9a3e8f3f3dd88795807775632befe54f`.
The only native change is mp_core56→57, migrations[], zero plugin targets,
retained checkpoint, no permission/trust metadata changes. Required native trust
and destructive acknowledgments followed normal policy. Apply143.812s/exit0.
Empty target is config4, SHA843e7e2b1b95; old image/worker/checkpoint are retained.

Actual native installation created both authority tables. Fresh production
authority observation returns schema_version1/policies[]/grants[]; direct counts
are0/0. The original nine tables are row/value-exact to baseline, including zero
app installations/features/grants/bindings/jobs/events and4principals/6members/
2workspaces. Browser40 reload shows the honest no-app home. This is an installed
schema/empty authority proof, not a per-record permission or concurrency proof.

`.local/meridian-phase3-final057-01/result.json` reobserves both cohorts after the
browser reload: populated18contacts/21events and all10tables exact; empty all9
tables exact; all protected target hashes/five private heads/4031source inputs
exact. Populated config18/imageb7eb5967 remains unchanged. No business write,
restore/replay, app admission, publication or cleanup. All new operations are
terminal; never rerun the old wrappers.

The user's100% zoom reply then enabled fresh matched directory/Acme record
captures on the populated56 cohort against Meridian. Native zoom1/scale1 and
1440x900/DPR1 are verified; actual font aliases share the same Geist Latin bytes.
See phase2 review and `.local/meridian-phase2-pair100-057-01/`. Complete CDP
originals replace a retained preview-clipped setup attempt, without image resizing.
The final057-02 readonly receipt confirms both cohorts' rows/targets/source pins
still exact after these read-only interactions. Native200% is now separately
requested; no response/acceptance assumed. Pages remains the active code item.

## Next action and remaining acceptance

Create the real thin private Pages consumer against the installed57 capability;
do not repeat the completed build/transition. Preserve both review cohorts.
Use Pages for native query,
relation/title, cache, two-writer/revoke ordering and checkpoint/restore proofs.
Fake SQL boundaries do not establish any of those installed claims.

P3.0 is not accepted until those installed proofs pass. Sharing/recovery remains
unaccepted until the real post-checkpoint revoke survives supported restore.
Pages authoring/editor/Home/tree, durable collaboration/history, installed visual
comparison, phases4/5 and phase2's native zoom/consumer breadth are still required.


## 16November2026: first Pages source and candidate58

Full five-phase Meridian goal remains ACTIVE, milestones1/5. Phase3 is roughly
a quarter through implementation work; its installed exit acceptance is0.
Private applications/external/pages now exists, branch codex/pages, local commit
ac9df6f2e0a758a524d897117b596ddb10ac3118. Initial0.1.0 source owns Page/immutable
Revision/actor Receipt/Preference/workspace Fence, typed services and bounded
binary content, independent hierarchy/access and shared-shell Home/library/tree/
editor/outline/info. It is NOT installed/admitted/accepted. Built-in templates,
complete tree continuation, collaboration/history UI and related-provider
integration remain actual implementation work, not delivered claims.

The actual Tiptap3.31.3 plain-JS extensions are locally locked. The439980-byte
IIFE includes41 selected dependency notices/integrities; ProseMirrorView1.42.9.
Actual editor commands/roundtrip/security probes, serialized-save/reconciliation,
actual Owl compilation and fake-native command/storage proofs pass. The actual
editor JSON producer passes the positive server validator. Useful content above
64KiB uses the existing binary seam, capped at1MiB per revision. App budgets/
reasons are explicit; no production capacity or installed-security claim.

This consumer exposed a real core saved-result gap: HTTP could return an old
service outcome before the record-specific handler check. ADR0096/candidate58
adds optional private Method.authorize_resource before outcome access/new calls;
bound native calls use the same hook. Actual Gateway.call source tests prove
positive replay then current revoke denial before outcome SQL, uncached ordering,
invalid/missing/false hook refusal, input validation and legacyNone behavior.
No Pages name/table/role enters this generic API. Compatible core58 is required.

The shared existing Lucide0.468.0 palette gains19 generic writing/library glyphs,
85total, with original66 geometries/license bytes exact. No React dependency or
editor in core. SDK/mp_core/web identities0.2.58/19.0.0.2.58/19.0.2.58.0 are source
candidates, not installed. Source058-02 has42 affected core checks; source058-05
has11 PagesPython+15Node+12nativeAssetPython+4sharedIconNode passes, freeze122/11
green. The earlier42 include six unchanged-policy materialization cases before
palette extension; complete new image audit is still required. No fullhost run.
Deterministic in-memory archive/real ArtifactValidator preflight is201412bytes,
sha256:a573d72d2f5f1b2876c56e822fbaba1de7c6d4b68aef659032001680c4afec95.
It was NOT retained/admitted/deployed. Source058-01 wrong test-module import and
02 invalid manifest icon atom are preserved, not green runs. Editor development
found/fixed shared toJSON attribute mutation during duplication. Unsupported
HTML correctly refuses; inline template handlers were corrected against Owl.
No image/live operation failed or retried during this source work.

The user-confirmed native200% check is recorded in native200-057-01. CSS622x394,
protocol live2.2/reference1.1 reflects common hostfactor1.1/exact2x ratio, not a
false raw2.0 assertion. Record/drawer and both list pages have no document
horizontal overflow. BUT sticky search covers pager summary/page-size near
maximum scroll: M2-V200-01 OPEN, no200% acceptance. Deep creation-field keyboard
probe inconclusive. Empty creation was discarded and default80-row list restored.
Fresh readonly after200-058-01 confirms main10/empty9 baseline tables/protected
targets/five older private heads exact. Human38 was unavailable to this browser
session and untouched. Reference39/48 and owned36/40 retained; user zoom unchanged.

NEXT: commit/build/audit ONE compatible app-free58, then coherent Pages image and
fresh owned cohort via normal install/review after actual absent/free/name checks.
Do not rerun terminal57/56 operations. Real populated query/relation/cache,
concurrent revoke/write, useful handbook and current-policy restore still gate
acceptance. Keep phase2 defect/visual breadth, phase4 adoption and phase5 final.


### Candidate58 image and fresh Pages cohort

Root source4658d2202a4 produced ONE image
sha256:15c720bfe35b2858eda3a1400b162544387f90c338f246095fcdfbaaa7ce7ea1.
Original builder exit1/188.687s was a post-build rtlcss version-check timeout.
Original failure/log/private record remain unchanged. The exact prior inspector
container disappeared through its own auto-removal; no forced cleanup/rebuild.
ONE verification-only continuation reused the unchanged standard30s checks and
passed pinned Node24.22.2/rtlcss4.3.0/seven notice packages, runtime source and
all-layer audit14layers3750files4031inputs/exact8runtime deltas/noartifacts.
Verified record is .local/meridian-phase3-verify-core058-01/candidate-build.json
(db1ce2134b4a...). It explicitly binds the failed original/provenance, not an
invented original exit0. No original record was relabeled or overwritten.

Fresh site attempt01 refused subnet overlap before creating ANY Docker asset.
Exact readonly reconciliation proves its two networks/six volumes/six possible
containers absent, no password file, inspect-only logs. Old host state/intent is
retained. A new independent02 attempt used observed-free10.218.160.16/28 and
.32/28/port18742; normal plan/prepare/initialize/publish completed once each.
Project mp-r0-r1releaseb3146f786aff, DB
mp_disposable_r0_r1_release_b3146f786aff, URL
http://release-b3146f786aff.localhost:18742. Target config1/image15c720bf,
SHA457c127ac7e0648eee04b42d8fa25dc787a42f93931f1ee991fd26ea701ae86f.
Fresh readonly baseline058 proves exact8 installed modules (core/web58),
zero apps/features/grants/bindings/jobs/events/resource policies/grants,
4principals/2workspaces/6memberships. It is not installed Pages qualification.

Before the first retained app archive, private source21da9a9 tightens metadata
Unicode-scalar schemas/guards before canonical outcome hashing and validates
search input;13 Python checks pass,15 unchanged Node proofs retained. Both root
and private authoring recipes produce the same archive0.1.0/27files201551bytes,
digest sha256:68dd99acadc33f9771229a1c377beb81c839f3088f9e83dcd3057d415cd6a07a.
The archive is retained privately, NOT admitted/installed. Only a TEST Pages
composition/portable recipe is added to deploy; the separate app-free policy is
unchanged. Docker context excludes host editor node_modules/cache and private
per-app .local, while native addon trees/explicit vendor assets remain available.
These are build-context hygiene, not new app runtime restrictions.

NEXT ONE coherent Pages58 image/build audit then normal admission/stage/plan/
review/register/approval/apply on this fresh cohort. Never replay terminal core
bootstrap or old failed-host attempt. Protected demonstrations remain intact.
Full five-phase goal ACTIVE, milestones1/5; phase2 native200 footer defect OPEN.


### Pages58 installed: first useful handbook and live defects

The nine-addon Pages composition was built once and normally admitted, staged,
reviewed, approved and installed on the fresh18742 cohort. Root b2934dabbc87,
private Pages21da9a9461ff, image e0a8c85febe82dd16d8664dc3f047ac971650dc75bd855512aed014b49e564e6,
archive68dd99ac/0.1.0. Terminal operation c2f41c3a-0fa3-44e3-be7f-6195f90c7460,
plan f32a6602fecc6e2185ede42ee21e2d13ca03a7cf1092ade2ac24d01d43540464,
completed once154.984s; targetconfig2. Never replay it or bootstrap/build wrappers.

Actual GUI created one Team handbook0c0c9fcf-e7e5-55d8-b6bb-28c4d08fc75f,
then saved three useful onboarding paragraphs. Reload retains exact content.
Fresh readonly handbook058-check-01 proves revision2/two immutable revisions,
two receipts/one resource policy/zero preferences/grants/jobs/outbox. The prior
zero-app-data snapshot is historical. Raw browser captures are in
.local/meridian-phase3-pages-visual058-01, including reload-persisted-handbook.png.

Installed defects OPEN: missing existing shell_context registration yields a
double sidebar; structuredClone on Owl Proxy fails recent/favorite preferences;
native rail icon falls back to cube. Source review also finds write-denial draft
loss risk and own-receipt reconciliation requiring write permission. These must
close in a coherent Pages0.1.1 successor before sharing acceptance. No live
source injection, no relabeling0.1.0, no read-access bypass. Comments/history,
sharing/concurrent revoke and current-policy recovery remain unqualified.

Goal stays ACTIVE/all five phases/milestones1/5. Phase3 roughly35% implementation
work, zero exit acceptance. Phase2 native200 M2-V200-01 remains OPEN; phase4/5
unchanged. Continue Pages0.1.1 source, focused real-Owl regression, normal build/
upgrade, useful comparison with the still-open Meridian reference.


### Pages0.1.1 collaboration successor source, not installed acceptance

The private successor fixes the installed duplicate context and Owl Proxy clone
failure through existing core seams. It adds real eligible-member policy-CAS
sharing, escaped immutable comment text/replies with author/manager resolve-CAS,
saved revision anchoring, and paginated history with readonly preview/restore as
a new current-CAS head. New pages.comment storage is private ordinary-RPC denied;
4000 chars/comment,2000/page,20/metadata page, within512MiB retained workspace
budget. No existing revision/comment body is rewritten or deleted. Historical
body access requires current editing authority under the workspace ceiling.

Known write denial disables the editor and keeps local unsaved writing separately;
read denial clears current server page/list/tree/panels. Recovery copy is explicit,
tab-only and never automatically resubmitted. Own minimal actor-scoped receipt
reconciliation now requires current read rather than write; no body, other actor
receipt or new write authority is returned. Full read loss still refuses.

Source proofs:19 Python app tests and22 real editor/Owl tests, including actual
reactive Proxy preference copy and mounted Share dialog with role selection.
One first harness lacked requestAnimationFrame in jsdom; retained node.txt, fixed
pretendToBeVisual and final node-v3.txt green. These are source/fake storage proofs,
not installed concurrency/access/visual evidence. Archive0.1.1 af90ebbada8ffbcefc6c3e0f4d3bbe513dc27c52e6e9b5b0910d457d6adce784,
208964bytes/27files, deterministic root/private recipes and ArtifactValidator pass.
Original0.1.0/archive68dd immutable. No core shipped bytes changed. Native rail
icon underscore/hyphen normalization remains a shared-shell finding for the next
coherent core batch, along with M2-V200-01; not an app-specific workaround.

NEXT normal successor build/audit, exact admission/stage/review/approval/upgrade
on the same18742 cohort, preserving handbook2 and current authority. Then real
handbook/share/comment/history/revoke comparisons. Goal1/5, all five phases remain.


### Installed0.1.1 and actual policy SQL counterexample

Pages0.1.1 privatec538376/root658c74d7 was built once34.781s, image
01e427564cc88255eb4c9c6ed2a1d98cffa2970b4af63b2d5871198c51ab1e30,
14layers3769files/3747corefiles exact/19appfiles. Normal upgrade7df47735-e101-4993-9f97-ac3f98d759ac,
plan6bd22b2baab96b27d50ad2fd5b022c6f3d029dc85d6229bbb7c25c164564e69a,
completed once165.532s; targetconfig3, SHAd15b8a4f. Handbook2/two revisions/two
receipts/resource policy/grants/original actors preserved exactly; new comment
table empty. This operation and build wrappers are TERMINAL, never replay.

Installed GUI: single Pages sidebar/no alert, favorite persists full reload;
history lists versions1/2 and actual preview contenteditable=false. A synthetic
Robin Test human/A-editor-only fixture was provisioned once through normal ORM,
private credential/no output; original actors unchanged, no admin/operator/B
access. Separate hostname session proves current page reader/no Save/readonly
editor before page sharing. Installed controls work through current API, not
injected state. Raw evidence pages011-visual-01; viewport/theme differ from the
reference, so this is workflow/defect evidence, not fidelity acceptance.

First actual Share (restricted+Robin commenter) failed500/uncertain. STOPPED,
no retry. App log shows PostgreSQL42702: generic resource_access.change_policy
used SET revision=revision+1 with a joined resource also carrying revision.
Readonly no-effect.json proves policy still1, zero grants/share receipts/share
gateway outcomes, handbook unchanged. Normal UI receipt check found none; old
dialog then closed only after durable rollback proof. No sharing success claim.

Core59 correction qualifies RHS rp.revision; no authorization/CAS/locking or wire
change. SDK/mp_core59, web58 unchanged. Actual helper-produced SQL ran against
session-local TEMP tables in the real owned PostgreSQL: old form reproduces42702,
new policy1->2/resource100 unchanged, staleCAS returns no row, public policy exact,
transaction rolled back. Source tests43 pass (resource/access/replay/recovery/
compatibility/native versions). Evidence policy059-sql-01. Mocked SQL boundaries
had missed the real joined-column ambiguity; this installed finding is retained.

NEXT commit/build one compatible Pages/core59 maintenance image, normal staged
core upgrade of both current native scopes, preserve all data/authority, then
fresh sharing/comment/history/revocation proof. Do not replay failed Share or any
old apply. Main18740/empty18741 remain protected; phase2/phase4/phase5 intact.
Open visual findings: Comments text squeezed in32px icon button; cover/icon lack
reference continuity; rail underscore normalization and native200 footer remain.
No gate acceptance; goal ACTIVE1/5.


### Core59 installed; Pages012 corrects actual editor-event loop

ONE normal maintenance build35.297s/image8b7ca04bf3ba7085c7895615f8ebf6d7ea88e447b08413d28788d69b42e0d1de.
Original wrapper expected platform_sdk instead of actual packages/platform_sdk
inventory prefix; failure retained. Verification-only audit passes14layers3769
files/exact3deltas/samePages011, no rebuild. Normal operation2287b4d1-ad60-4040-8a7b-517884870b14,
plan32f4d2c1a8dd615adcd5167b6ed3715ea7e3b7c453dccbeea281b64165dcc03e,
completed once161.672s/config4/target9f7ddcae. A postcheck incorrectly expected a
workspace policy bump: actual core-only deploy preserves all baseline tables
exactly (install_metadata.py139 excludes all-deploy targets). Fresh readonly
reconciled-complete.json binds original success/failure, no replay/table edit.

Fresh GUI Share now succeeds: restricted page, Robin read+comment, policy2.
This then exposed a real app integration bug: Tiptap setEditable emits update by
default. Access refresh marked unchanged content dirty, and savedDetails changed
editable again, forming an autosave loop. Normal Leave unmounted the editor and
stopped it. A late callback then hit null page; trace retained/closed. Readonly
proof finds handbook revision50/50 immutable revisions,48 redundant copies exactly
equal to revision2,51receipts(1create49save1share),policy2/twoapproved grants,
zero comments. Independent later readonly snapshot confirms counts stable. No
data loss, pruning, normalization or manual repair. Actor/target unchanged.

Successor0.1.2 filters actual non-doc Tiptap update transactions, suppresses mode
events at all controller setters, detaches flow before destroy, and guards late
callbacks before/after awaits. Real pinned editor regression proves default mode
updates generate zero content callbacks, actual edits one. Total26Node19Python
pass; one test fixture lacked full head DTO, corrected before final node-v2.txt.
One log redirection used wrong cwd and refused before Node/build; corrected actual
editor build440010B/41notices/hash608d5cf8. No dependency/global installation.

Same successor carries reference continuous cover/icon/title, full writing width
through the existing AppLayout, one Outline/Comments/Info inspector navigation,
history under Info, quiet header, and tree-limit help only when truncated. These
are app-owned layout selectors/shared tokens, no domain CSS in core. Core>=59
required. Deterministic archivef3ac97d6addd1bd10da43ef3747e266870b798ac41d2a40cf50432f19f865d0b,
209406B/27files/root-private equality/ArtifactValidator passes. Original011 kept.

NEXT commit/source-build/audit ONE Pages012/core59 image; exact normal upgrade
preserves all50 revisions/current policy2/grants. Then real comment/reply/resolve,
history restore-as-new, idle stability/access refresh and two-session current
revoke tests. Loop and native200/carryover gaps remain unaccepted until installed
proof. No further current011 editor mutation. Goal ACTIVE1/5/all phases intact.


### Installed Pages012: real commenter workflow and revision recovery

Rootdf556573/private62b3808 produced ONE image
b6c4140426cd293e6b823f79a58db5c7db7cabce1d17b3d9a521ac06f88fffc1,
32.204s,14layers3769files/3747core59 files exact/19appfiles. Normal upgrade
f98ac67f-4eb9-4cf2-b9f7-c9d6c8e4254d/plan
a89f141f3d335a002eb72dde58fae4090e9182ef8101d25cfd2169fba21f2a30
completed once161.828s,config5/targetf5b5058d. All50 prior revisions/receipts/
policy2/two current grants/original actors preserved. No build/apply retry.

Actual GUI Robin session50 (separate hostname/cookies) keeps body readonly/no
Save but can post a page comment. Owner49 reads it, replies, resolves the root.
Those actions leave body revision50 unchanged. A genuine sentence edit reached
52: one typing tool timed out after a visible partial sentence; only the remaining
suffix was entered, yielding two normal autosave checkpoints51/52. No whole-input
replay. Actual readonly preview50 then explicit Restore-as-new produces53. All
old bodies remain;53 exactly equals50 and original useful2. Current comments
remain, marked earlier saved revision. No phantom body updates across subsequent
panels/theme reload/matched capture. Fresh readonly workflow-check-01 proves
53revisions/57receipts/2comments/root resolved revision2/current policy2 and grants
unchanged; no jobs/events. The48 redundant011 revisions remain honest history.

The new continuous cover/icon/title and quiet header/inspector navigation were
visually compared with Meridian. Raw equal1280x720/DPR1/dark PNGs and protocol
layout metrics in pages012-visual-01. Agent JPEG screenshot applied an unexpected
surface scale; those originals are retained as INVALID fidelity comparisons.
Actual CDP captureScreenshot/fromSurface/explicit1280x720clip/scale1 matches CSS
viewport and visual zoom1. No independent image resize. This is a controlled CSS
comparison, not native200 proof. Temporary metric override cleared and original
light appearance restored; natural1543x883/DPR1. Original reference39/48 kept,
comparison copy51 retained. Operator49 and Robin50 owned handoffs, main36 user200
and empty40 untouched. Main/empty fresh after-pages012-01 proves all10/9 baseline
tables and protected targets/older private heads exact.

Fidelity critique OPEN: discussion needs stronger comment cards/avatar/time
hierarchy and a reachable composer; writer/inspector need independent scrolling;
filter/search-tree, real child pages, templates and linked records still required.
Shared rail icon normalization/M2-V200-01 native footer remain. No blanket visual,
accessibility or phase3 acceptance. Phase3 roughly45% implementation/zero exit
acceptance, milestone1/5/all five phases intact. NEXT current downgrade/revoke/
two-writer/native query/cache pressure, retain drafts and inspect failures, then
coherent remaining authoring/integration slice and current-authority restore.


### Current-authority pressure and Pages013 source

Pages012 actual owner/Robin pressure produced correct server refusal with no
extra comment/outcome: commenter to reader policy3, then fully revoked policy4.
Known read loss cleared page content but left stale pager totals; denied unsent
text lacked visible recovery; navigation prompted twice. Exact normal Share
restored the original commenter assignment as monotonic policy5, with53 immutable
revisions/2comments/60receipts and original bodies/actors/memberships preserved.
Evidence: .local/meridian-phase3-pages012-revoke-01/{result,restored-result}.json.
No hidden authority edit, old-policy rewind or command retry.

Successor0.1.3 now explicitly retains only own tab-local comment text and frozen
submission metadata, distinguishes known refusal from uncertain receipt checks,
clears all inaccessible totals/outline/filter caches and rejects late reads.
One navigation confirmation clears discarded composer state. Sidebar filtering
uses the existing authorized list service; observed counts never invent data.
Desktop writer/300px inspector scroll separately; comment composer stays in the
inspector footer, narrow/short views revert to inline scrolling. Reference cards
reuse shared avatar/tone tokens. No Pages-specific core selector or authority
change. The editor library is unchanged.

Focused source:19 Python/33 Node pass, including real Owl template compilation,
escaped recovery rendering, same-key/no-new-submit reconciliation, late-response
and one-leave regressions. Logs .local/meridian-phase3-pages013-source-01/. A
private one-line shell edit failed from quoting before any write; corrected via
literal script, no runtime failure. This is source evidence, not installed proof.
NEXT normal immutable013 package/build/upgrade then actual denied draft recovery,
filter/keyboard/composer/visual comparison. Phase3 remains unaccepted, milestones
1/5. Native200 M2-V200-01 and phases4/5 remain required.


### Installed013 and useful handbook child; hierarchy defect retained

ONE39.266s build b1966461/14layers/3769files/core3747 exact from root62bc037c6e0,
private631256d; archive7f2d0e56/211722B/27files. Exact99226624/plan4c0c7f8a normal
upgrade completed177.860s/config6/target0f8c1915. Original53revisions60receipts/
2comments/policy5/current actors preserved; no core or other target change.

Actual Robin known comment refusal now exposes exact own recovery text in a
readonly dialog. Full read revoke clears page/tree/outline/all badges and pager
labels; one Leave confirmation, no double prompt. Normal owner Share restores
commenter monotonically as policy8/63receipts; no new comment/outcome. Fresh
readonly revoked/restored proof in pages013-visual-01; no SQL authority mutation.
Unknown network submissions remain source-tested only. Shared actors unchanged.

Matched original CDP PNG1280x720/dark/zoom1 shows continuous cover/title close to
Meridian. Actual PageDown in discussion and Control+End in editor independently
scroll, outer body0/send composer bottom704 of720; no horizontal overflow.
760px reflow uses inline block/auto scroll with0 horizontal overflow. Temporary
metrics cleared, original light appearance restored; user18740 native200 remains.
Open discrepancy: our inspector starts below the app header, unlike reference.

Real owner created child8bbc6446 Your first week:3heading sections,3task checkboxes,
4row owner/outcome table, useful buddy/first-task/review/demo prose. Rich normal
clipboard paste and one checked task persist after reload as childrevision3.
Fresh readonly handbook-check proves2pages56revisions66receipts2comments; original
handbook53/history/current authority exact. Clipboard initially empty restored
through writeText after empty-item list refused; no content/source injection.

First actual Expand parent revealed TypeError reading slice: ContextNav passes
id string; app read item.id. Failed before tree I/O; error/screenshot retained in
pages013-handbook-01. No repeat/waiver. Collection badges also retained prior1
until reload after create; invalidate on relevant mutations in014. Source audit
confirms caller fix, no core contract change. Detailed014 plan is now in phase3
plan BEFORE implementation. Full goal active1/5; phase3 unaccepted.
Fresh after-pages013-01 proves protected main18partners/21events/empty0app all
baseline tables/14targets/5older private heads exact.


### Pages014 coherent source checkpoint

Private2763f8c41387ff5e1f31a3a7ff1be4ce1b00c147/0.1.4 implements the planned hierarchy/template slice. The
actual shared ContextNav producer now calls the corrected string-id app callback;
visible saved expansions reload through authorized20-row tree reads. Known counts
invalidate after mutations rather than displaying the old1 after creation. A
current readable parent supplies the breadcrumb, never an inaccessible title.
Move selects among current writable destinations through paginated list UI; root
is explicit, current/self/readonly options disabled, server CAS/cycle checks stay.
Template toggle is a real metadata revision; Use/Duplicate calls one new app-owned
atomic duplicate method. Current source read and destination create/write checks
precede cached outcomes; workspace fence/quota precede new policy/page/head.
Only the current canonical head copies; source history/comments/grants stay put.
Deterministic actor/workspace/key destination and frozen same-key UI input remain.
Inspector starts alongside the writer header, preserving independent scroll and
inline narrow/short reflow. No core/framework/schema changes or migration.

Source25Python38Node pass (actual models with bounded fake storage/authority;
actual Owl and shared ContextNav/pager producer). Initial harness expected9 versus
new10 templates, lacked real tree fixture, duplicated a ContextNav stub binding,
and omitted DOM document for the actual shared pager; corrected without changing
production guards. Logs pages014-source-01; no installed proof inferred.
Deterministic archive dcd097587b0f230970c01010f0528690db8d8170e1e663a211296b07a3e76b3a,
213836B/27files, root/private recipe equality/real validator. Editor bundle and
locked dependencies unchanged. NEXT one image/audit and exact normal upgrade
preserving all2pages56revisions66receipts2comments/policy8, then real tree/move/
template-copy/authority/visual checks. Full phase3/lifecycle/import/integration,
phase2 native200 and phases4/5 remain unaccepted. Goal ACTIVE1/5.


### Installed014: real hierarchy/template adoption and fresh preservation

ONE32.328s imagea41680fa/14layers3769files/core3747exact. Normal8bb6a083/plan
c4ef0107 completed196.218s/config7/target17dab9d7; old2pages56heads66receipts/
policies/grants/actors preserved. No source injection or apply/build retry.
Actual ContextNav expand/load/preferences/reload passes; sidebar first filter
returns2 authorized flat matches. Parent breadcrumb is current readable data.
Useful child unchecks task4, template5, rootmove6, originalparentmove7; same current
body throughout metadata moves, all older heads remain. Robin reads source
readonly/no Save, uses template once, becomes owner of new independent page1,
checks only own task as2 and reloads. Fresh proof3pages62heads72receipts2comments,
1copy receipt/outcome; source7 body exact in copy1; source taskfalse/copy2 true.
Original handbook53/current authority exact, no cloned grants/history/comments.

Matched dark1280 originals now put inspector alongside header/globalbar56;
cover128, rootheader55, composer704/720. Three-crumb header wraps85px at1280:
M3-H014 open. Generic rail underscore normalizer fallback M3-I014 open for shared
batch, not app-specific fix. Natural light structured-child screenshot retained;
all temporary comparison metrics cleared and original appearance restored.
Protected after-pages014-01 proves main/empty data/14targets/fiveoldheads exact.
See meridian-phase3-review.md for actual proof classes/checklist/open boundaries.
Phase3 roughly55% implementation work, zero exit; full goal ACTIVE1/5. NEXT real
concurrency/current authority/uncertainty pressure then remaining authoring and
integration; system recovery/lifecycle, phase2 native200 and phase4/5 required.


### Actual concurrent writers —014 pressure

Owner opened Robin copy2; Robin checked second task and saved3. Owner then
submitted stale2 with own suffix Draft.; actual409/CONFLICT retained the losing
editor and did not overwrite the winner. Fresh readonly concurrency-01 proves
3pages63heads73receipts, only one new winning head/receipt, original source7/
handbook53/current authority exact, rejected suffix absent from storage. Losing
own text copied normally to private evidence before explicit Leave; clipboard
restored, winner reload tasks true/true/false, no replay/remaining draft.

M3-C014 OPEN: conflict alert has no explicit Recover local draft/Reload current
path although SaveFlow retains content. Leave also calls the known failed save
unresolved. Correct before acceptance: distinguish known conflict from unknown
submission; expose actor-owned JSON recovery separately, require explicit discard
or recovery before loading the current winner, never rebase/resend automatically.
Source plan is activated by this installed finding; keep current CAS/receipt/
permission guards. Combine with M3-H014 action-density correction in the next
coherent authoring source slice, then actual conflict recovery/new save proof.
Current counts supersede earlier62/72 checkpoint; full goal remains ACTIVE1/5.


### Pages015 conflict correction source ready

Private56bf0e0121403c3f4dec4f08776fd1e8e39a01fe/0.1.5 preserves own canonical JSON on every known conflict
change notification. Recovery is separate from current server content. Explicit
Load current saved version requires confirmation, retains the latest local copy,
and only fetches the winner; no save/rebase/new key is issued. Unknown outcomes
and release-token conflicts do not offer that route. Known failed CAS Leave
wording is accurate. Busy command/reconciliation prevents new metadata actions.
Saved header now shows quiet Saved status, omits redundant disabled Save, and uses
an accessible icon panel control. No core/model/schema/dependency/editor change.
41Node pass including actual controller confirmation/no-resend/unknown refusal
and installed Owl templates;25Python prior model evidence carried unchanged, not
rerun. Logs pages015-source-01/node.txt. NEXT deterministic archive, one immutable
image/audit and normal upgrade preserving3pages63heads73receipts/2comments/current
authority, then actual conflict recovery/current winner and deep1280 header.
Current site remains014/config7; no live source injection or old operation replay.
Full roadmap ACTIVE1/5; remaining integration/import/restore/lifecycle and2/4/5 intact.


### Pages015 installed; recovery walkthrough next

ONE41.610s build15adc7ed/14layers3769files/core3747 exact, archiveadc2afe2/214123B.
Exact4be76428/plan8cd786e0 reviewed same2scopes/backup/trustackonly; normalapply
completed197.312s/config8/targetd05dc377. Fresh proof all3pages63heads73receipts/
2comments/current resource policies/grants/actors exact; no replay/waiver/corechange.
Owner/Robin reloaded; actual header Saved/no redundant Save/iconpanel renders.
Old first-installed screenshot retained. This is installation/basic rendering
proof, not yet installed conflict-recovery or deep1280 acceptance. NEXT repeat
owned two-writer pressure, use explicit JSON recovery/current-winner confirmation,
verify no overwrite and original key behavior; then matched deep-header check.
All remaining phase3/phase2/4/5 gates preserved. Full goal ACTIVE1/5.


### Installed015 recovery and compact-header proof

Actual owner3 vs Robin4: Robin checks third task/saves4; stale owner3 suffix
Kept draft. refuses. Explicit Recover local draft opens readonly own canonical
JSON6468chars; original retained in pages015-conflict-01/own-draft.json. Explicit
Load current saved version confirmation fetches winner4 with all3tasks true/no
losing suffix, while the own JSON copy remains separately available. Normal local
Discard after copying clears only recovery state; no second Leave/no retry.
Fresh readonly proof3pages64heads74receipts2comments shows exactly one new winning
head/receipt, all prior history/source template7/handbook53/current authority exact.
Recovery/reload makes no write. Unknown-network submissions remain source-only.
M3-C014 closed within this actual two-writer boundary; no universal merge claim.

Actual1280x720/DPR1 three-part Pages/Team handbook/Your first week header is55px
(previous85), inspectorY56, document horizontal overflow0. Original PNG/metrics
in pages015-conflict-01/deep-header-1280.png/header-1280.json. Temporary override
cleared. M3-H014 closed for this deep-header case; remaining whole scene/RTL/
native200 checks are not inferred. M3-I014 generic rail and M2-V200-01 stay open.
NEXT activate remaining authoring/integration source audit and detailed plan:
import/export, explicit reorder and typed current-authority links/backlinks with
real providers. System current-authority recovery/lifecycle and phases2/4/5 still
required. Full goal ACTIVE1/5, phase3 unaccepted. No source/image/authority change
in this walkthrough; old failure traces and all releases retained.


### Remaining authoring activated;016 transfer backend source

Fresh meridian-phase3-authoring-plan.md precedes implementation, with exact current
BinaryEndpoint/Pages/Taskfiles seams and remaining Markdown/provider uncertainties.
Core binary gateway already bounds bytes/metadata, CSRF/current scoped actor and
protected whole downloads. No core customization needed for JSON transfer.
Private99869b13c7c314b70be3e8c14100181dbbea6aea/unpublished0.1.6 now registers json-transfer: original
raw JSON validates before editor coercion/page creation, raw SHA binds frozen key,
current destination authority and receipt replay recheck, quota before new policy/
page/head; default reader policy and one immutable canonical revision. GET reuses
existing authorized revision download/history editor guard. No privileged URL.
Actual handler/fake persistence counters + prior models total28Python pass0fail
0.199s. Invalid UTF8/duplicate keys/unsupported node/overlimit/wrong digest/changed
raw samekey/current destination loss/parent/quota refuse with no extra creation.
These are source proofs, not installed atomicity. UI/Markdown/reorder/typed links/
real providers still IN PROGRESS; no016 package/build/install or core/source
injection. Installed015 remains3pages64heads74receipts/config8 unchanged.
NEXT finish transfer UI/original-byte confirmation/export, audit/pin Markdown
parser before use, then organization/current-readable links/providers per plan.
No half-working controls. Full goal ACTIVE1/5/all remaining gates retained.


### Transfer UI and timely Markdown audit

Unpublished016 now has actual Import dialog/file choice/title/confirmation,
original-byte SHA/key freezing and same-input retry on unknown results. No editor
coercion before server validation. Export saved JSON first fetches current page
and verified current head, refuses denied reads, downloads only saved content;
filename normalizes/strips controls and bounds Unicode length. Actual-controller
and Owl compiler cases now44Node pass0fail (pages016-source-01/node-transfer.txt),
28Python prior import/model evidence carried unchanged. No installed transfer
claim,016 build or source injection. Private UI sourceHEAD recorded in capsule.

Primary research16November:
[Tiptap installation](https://tiptap.dev/docs/editor/markdown/getting-started/installation)
and [MarkdownManager](https://tiptap.dev/docs/editor/markdown/api/markdown-manager)
show the Markdown bridge/standalone parse+serialize seam, currently labeled Beta.
Registry metadata saved pages016-source-01/markdown-3.31.3-registry.json verifies
candidate @tiptap/markdown3.31.3 MIT peers EXACT core/pm3.31.3, dependency marked
range^17.0.1. No install/lock change yet. Pin actual resolved parser before use.
The [attribute-parser advisory](https://github.com/ueberdosis/tiptap/security/advisories/GHSA-j95f-988m-3j2f)
still has broad affected metadata plus patched3.30.5; do not infer safety from
version ordering alone. Actual existing core3.31.3 source has parseShortcodeAttributes
using tokenizeAttributes and no old attributeUtils.ts at the cited path. This
identifies the exact next audit/test target, not a safety waiver. Require actual
complete-tokenizer scaling and unsupported-node/HTML/escaping tests on the lock.
NEXT pin/inspect package source, bounded loss-aware Markdown conversion with
worker timeout where appropriate; remaining controls/reorder/typed links/providers
and all installed/recovery/lifecycle gates retained. Full goal ACTIVE1/5.


### Exact Markdown pin and complete-tokenizer source proof

Private0bf64603bcd510c6e588fd5ab869a6b1c711bad6/unpublished016 now pins @tiptap/markdown3.31.3 and
marked17.0.6 locally, MIT. Only2new dependency entries; all previous lock entries
exact. Install ignored scripts/no global install/npm upgrade. Registry/lock/license
hash proof pages016-source-01/markdown-lock-check.json. Existing shipped editor
bundle/notices remain unchanged until worker integration/build refreshes closure.

Actual MarkdownManager with existing extensions handles headings1–3/tasklists/
rectangular tables/safe links and normal roundtrip. Pure helper rejects raw HTML,
images/unsafeURLs/undeclared token types/invalid Unicode/oversize; export rejects
unsupported record nodes, underline, alignment and merged/width-specific tables
with explicit JSON fallback. Loss metadata explains IDs/history/sharing are not
Markdown. Initial positive test exposed actual marked checkbox token, added only
that known supported token after inspecting lexer output; no broad HTML allowance.

Actual core default COMPLETE block/inline tokenizer advisory families now assert
probe token returned (not a no-op call),3-run median/8x input/isolated5s worker.
Final source run48Node pass, including these cases. Bound evidence reports block
~0.65ms->3.03ms, inline~0.09ms->0.80ms in dedicated run; no general complexity or
security-clean claim. Results in markdown-attribute-scaling.json; full run receipt
node-markdown.txt may carry later measured values. No browser conversion worker/UI
MD controls or installed qualification yet. NEXT integrate dedicated browser worker
with hard timeout/termination, actual loss-aware import/export confirmation, exact
licensed vendored worker closure, then remaining editor/reorder/links/providers.
All phase3 lifecycle/visual and fullphase2/4/5 remain. Live015 data unchanged.


## Pages016 coherent transfer/controls source checkpoint -16November

Private4561be47202207f9ab243576c684dbade9f138f2/unpublished016 now implements
JSON and supported Markdown import/export plus paragraph/heading/alignment
controls. Dedicated2s worker terminates on timeout/cancel/error, no main-thread
fallback. Export re-parses and compares semantic content, refusing unsupported
or silently lossy structures with JSON fallback; Markdown identity/history/sharing
loss requires acknowledgement. Actual parser link-title output differed from
the app schema: unsupported titles now refuse, ordinary links normalize to the
existing app attributes. New-import missing block IDs are deterministic per
page/path, supplied IDs/old bodies unchanged. Same-input unknown import retry
freezes bytes/key/title; export confirmation rechecks current head and authority.

57Node pass (actual worker bundle/real editor commands/controllers/Owl plus
counterexamples),30Python pass (actual import handler with bounded persistence).
Evidence .local/meridian-phase3-pages016-source-01/node-release-source.txt and
python-worker-final.txt. Shipped editor remains byte-exact440010B/608d5cf8;
new worker482495B/5e7347a7,43licensed package closure/notices. Actual bundled
worker parses useful heading/task/link without DOM. Source proof only; no016
archive/image/installed acceptance yet. Live015/config8/3pages64heads74receipts/
2comments remains unchanged. Next deterministic package/ONE clean image/normal
reviewed upgrade and real transfer/controls visual workflow, then remaining
reorder/current-readable links/providers/system recovery/lifecycle. Full goal
all5phases ACTIVE1/5; phase3 zero exit acceptance; phase2native200/4/5 retained.


## Installed016 transfer refusal and017 editor-schema correction

ONE016 build57.578s/image23b5b871/14layers3771files/core3747exact; archive
d7125ecc/373608B/29files. Normal6e464591/plan7bb8625d completed/config9/target
bb5dfd83. Original3pages64heads74receipts/comments/policies exact across upgrade.
Actual installed Markdown worker imported useful heading/tasks/table/link once
as fd77c30c/First-week check-in revision1. Explicit loss acknowledgement required.
Its first task edit was refused VALIDATION_FAILED; one local heading edit followed
before the badge was inspected. Both local changes preserved as rendered text and
rich clipboardHTML in pages016-transfer-01; copied draft then explicitly left.
Readonly proof4pages65heads75receipts/newpage1, original rows/authority exact;
no refused-save receipt/head. No positive editable-transfer claim.

Actual pinned Link always emits title:null, absent from the app-owned server
schema. Source real imported editor/task-click producer reproduces the refusal.
Unpublished017 a436f4a047ec9571d0c31eef1d0ff548be7ea82d owns an extended Link schema without that unsupported
attribute. Server validation is UNCHANGED, including refusal of title:null. Actual
producer/consumer fixture succeeds; forged old null-title witness still refuses.
Link is now direct exact3.31.3 already in old lock, every transitive entry exact.
Import copy distinguishes original validation from normalization; known400 save
leave warning no longer calls it unresolved.59Node/31Python pass. New editor
440114B/91e0cd00; worker482599B; same43licensed packages. At this checkpoint the 0.1.7 install was pending.
The upgrade subsequently completed. Its receipt and the next installed workflow check are indexed by [implementation status](implementation-status.md). Organization/links/providers/recovery/lifecycle,
phase2native200/4/5 remain. No retry of old operations/source injection/cleanup.
