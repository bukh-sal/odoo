# Modular Platform implementation

## Starting or resuming work

Read [implementation status](docs/implementation-status.md) first. It owns the pause state, selected item, next executable check and evidence needed to advance. Use the [product north star](docs/product-platform-roadmap.md#north-star-and-starting-point) to judge product tradeoffs. The [Meridian plan](docs/meridian-fidelity-plan.md) owns the phase exits. Use the local capsule linked from status for site identifiers and receipts. Historical plans, work logs and chat handoffs record what was known at the time. If an old instruction names a completed step, use the receipt and current status to resume at the first outstanding user outcome.

For a different computer, start with the [machine handoff](docs/machine-handoff.md).

On reactivation, take one selected item through its installed user or author workflow. Report what the user could do, what persisted or failed, and which decision the evidence supports. Batch compatible changes; choose focused checks during iteration and retain the required final qualification. For a repeated failure, follow specification section 25.4: use the previous result to select a different hypothesis or reconcile an uncertain operation before another write. When the item passes, update the status and continue with its successor. Create the next large section's detailed plan at activation.

Keep the [development friction log](docs/development-friction.md) current. Capture concrete annoyances, surprising constraints and workarounds found in core, app authoring or qualification before handoff. Link the evidence and update an existing entry when the issue recurs or is resolved.

## Product direction (user clarification, 7 November 2026)

This is an independently owned hard fork, not an Odoo-compatible distribution.
Do not preserve compatibility with Odoo releases, third-party Odoo addons,
hosted services, marketplace or historical folder boundaries as a design goal.
Retain useful framework behavior and modify/extract the core directly when that
produces a simpler platform than another adapter. Organize by platform engine,
framework services, optional applications, examples and tests, rather than a
permanent upstream-versus-platform split. Preserve attribution/provenance and
our own supported contracts, data migrations, security and recovery guarantees.
Source removal/moves still require dependency/import/asset/data checks and
affected qualification; do not delete useful regression tests for module count.
See `docs/architecture-decisions/0071-owned-fork-and-addon-boundaries.md` and
`docs/addon-retention-review.md`. The user authorized implementing the cleanup/extraction/restructuring and
release requalification under the local-only planning records (currently
`.local/removed-from-public/planning/addon_cleanup.md`) on7 November2026.

The user authorized implementing the local-only planning specification (currently
`.local/removed-from-public/planning/modular_platform_spec.md`) v1.1 through R1,
with local Git commits and disposable container tests. No publication, paid services, production deployment or destruction of existing user data is authorized.

Read the selected item's linked evidence and ADRs. Read the local-only specification in full on first implementation, and relevant sections on resumption. Section 25 governs sequencing, evidence and repeated failures. R1 completed the G0 baseline, G1 feasibility, G2 contract freeze and G3-G7 vertical slices and qualification for its recorded combinations. Revalidate an affected guarantee when its inputs change. R2/R3 are excluded.

Keep one active work item. Update the status/checklist, acceptance results, blocker register, work log and next-action resume capsule after meaningful results and before stopping. Give rough progress using the gate weights and actual verified work, separately from acceptance counts. Do not inflate progress for documentation or generated files.

Use the explicit installed Python interpreter or isolated environments; do not change global Python. Use project-owned, clearly named disposable Docker targets. Never reset unknown databases/volumes. Preserve upstream source/license notices and record substrate edits in `docs/upstream-patches.md`.

Native Python and same-origin frontend plugins are trusted. Workspace gates, independent executor approval and scoped technical identities must follow the specification. Do not turn grant metadata into a sandbox claim. Do not spawn sub-agents unless the user or applicable higher-level instructions explicitly authorize delegation.
