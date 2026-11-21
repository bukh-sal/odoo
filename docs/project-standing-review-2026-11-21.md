# Project standing and restart recommendation

21 November 2026. Planning review during the user-requested pause. The last installed observation is from 16 November. This review used repository history, phase reviews and operation receipts. Current service availability and browser state have not been checked.

## Direction

Keep the [product north star](product-platform-roadmap.md). Someone should be able to choose independently owned applications, use them together to finish useful work, and retain control of their data as applications are upgraded or removed. The eight-addon core, Meridian design baseline and lifecycle guarantees each serve that outcome.

Keep the [five Meridian exit gates](meridian-fidelity-plan.md). Change the order of the next demonstrations and the size of the work batched between them. The greatest remaining product uncertainty is whether an independent author can deliver the same quality in a different application using the documented shared components. More features in the first proof app alone tell us little about that.

## What the evidence earns

| Area | Demonstrated | Open |
| --- | --- | --- |
| Foundation and application lifecycle | R1 99/99 and PP01–05 have scoped acceptance. Clean eight-addon images, optional apps, populated upgrades, removal and recovery have historical installed evidence. | The supported combinations are specific. The final Meridian combination needs its own qualification and an explicit boundary for any evidence carried forward. [Product roadmap](product-platform-roadmap.md) |
| Shared shell and native views | Phase 1 accepted. An installed Partners directory, native record reader, creation flows and paired Meridian captures exist. | Phase 2 remains open. At confirmed native 200% zoom the sticky search obscured part of the footer. Keyboard access to deep creation fields was inconclusive. Matched menu, selection, error, theme and remaining consumer checks are still due. [Partners review](meridian-phase2-review.md) |
| Independent Pages app | Real handbook, child checklist, scoped sharing and revocation, comments, revision restore, template copy and conflict recovery. Installed use exposed an ambiguous SQL column in framework policy updates. The fix belongs in shared resource authority. | The next defect was app-specific. A real Markdown import succeeded, but the editor produced an unsupported link attribute on the first edit. Pages 0.1.7 corrects the producer while retaining server validation. Its upgrade succeeded. A successful edit, save and reload of that imported page still needs installed evidence. [Pages progress](meridian-phase3-progress.md) · [Authority decision](architecture-decisions/0095-current-resource-authority.md) |
| Reuse, integration and release | Earlier Workboard and Documents workflows give us existing consumers with real data and behavior to compare. | Meridian phase 4 adoption and phase 5 acceptance remain open. We need an installed second-author example, a useful cross-app journey, and current accessibility, authority, recovery and removal evidence. [Phase exits](meridian-fidelity-plan.md) |

**One of five Meridian milestones is accepted.** Two others contain substantial installed work. The original R1 and product roadmap counts answer different questions. An aggregate percentage would conceal the outstanding reuse and lifecycle risks.

## Return on the recent work

The installed checks earned their cost when they changed a decision. They identified a framework access defect missed by mock SQL, an app-owned editor incompatibility missed by source tests and a real accessibility defect that desktop screenshots missed. The same distinction should guide future changes. Record an app limitation with its actual user impact, its reason, and whether the app or framework owns the remedy. A second consumer or an authority requirement is good evidence for a shared primitive.

The process also became expensive to follow. In the ten root commits after `90c5b87f1e76` through `b8622729f83`, the root diff touched six documentation files. Pages code was developed in its separate private repository. The resulting records describe real improvements, but multiple summaries drifted apart. At pause the public status still pointed to Pages 0.1.4 and the private capsule still showed an active apply. The durable completion receipt already recorded 0.1.7. Commit counts alone would miss both the implementation and this coordination cost.

For each subsequent batch, name the user task, the failure it could expose and the evidence that would close it. Use focused tests while iterating, group compatible fixes for the installed comparison, and run the full qualification on the frozen combination. Keep one current restart pointer and link to the detailed evidence. Use paired screenshots at actual visual decisions. Keep immutable build, approval and recovery procedures for changes that cross those boundaries.

## Recommended implementation goal

> On the eight-addon app-free core, demonstrate that people can find and edit a partner, collaborate on an onboarding handbook, and follow related work across independently installed apps. Show that a second app author can reproduce the Meridian-based interaction and visual quality using the documented shared components. Accept the combination when installed walkthroughs, accessibility checks and lifecycle evidence establish usability, current access and data preservation.

The revised wording and execution order are now incorporated into the [Meridian plan](meridian-fidelity-plan.md) and [implementation status](implementation-status.md). This dated review records the rationale. The existing paused goal still owns all five exits. The original plan retains the full scene list and Pages obligations. Any later scope reduction should name the user outcome lost and obtain a product decision.

## Restart order

| Order | Work and exit test |
| --- | --- |
| 1. Finish the interrupted user task | Read the completed 0.1.7 receipt and check the disposable site's target against generation 10. In the installed app reopen **First-week check-in**, the imported page at revision 1. Make a fresh checklist edit and save, reload in a fresh view, and verify the task, link and surrounding content. Expect one intended revision and receipt, with existing history, comments and authority preserved. If the save fails, reconcile its outcome before any further write. The completed upgrade must never be replayed. |
| 2. Close the known native usability gap | In one shared UI batch correct the Partners footer overlap and investigate the generic navigation icon finding. Show the full pager and keyboard access to the last creation field at real 200%, then review the outstanding native scenes against Meridian. Record any remaining phase 2 exceptions explicitly. |
| 3. Test the author experience early | Bring forward one phase 4 slice before expanding Pages further. Use Workboard list → board → task → return. Follow the author guide, identify shared components versus app-owned behavior, and verify a shared style change reaches native Partners and Workboard. Compare installed screens and keyboard flow. If an app-local workaround is necessary, record exactly what the shared contract lacks. Write the phase plan against the installed versions at activation. |
| 4. Complete the useful connected journey | Finish the outstanding Pages transfer, organization, links and provider work against the handbook workflow. Demonstrate an authorized link to a real record, return to place, and behavior with a missing provider or revoked access. Complete the remaining app adoptions and comparisons in the existing plan. Keep new editor features in the backlog unless they unblock a stated outcome. |
| 5. Qualify the frozen combination | Close remaining visual, keyboard, narrow, RTL, native zoom, motion and contrast findings. Prove clean install, populated upgrade, current-authority recovery, normal removal and final eight-addon closure within the existing gates. Deliver the author example, paired screenshot index, exact supported combinations and remaining limitations. |

**First progress report after reactivation:** show what happened to the imported checklist after save and reload. **Next product decision:** after seeing native Partners and independent Workboard beside Meridian, decide which shared surfaces still need investment. Detailed implementation plans remain just-in-time.
