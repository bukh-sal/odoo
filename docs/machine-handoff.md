# Modular Platform machine handoff

Prepared 1 December 2026. The Meridian parity goal is paused. Resume it only when the owner asks.

## Start here

1. Read [implementation status](implementation-status.md), [AGENTS.md](../AGENTS.md), and the [current acceptance plan](meridian-app-parity.md#saved-views-and-workflow-groups). The private planning files in the transfer kit belong under `.local/removed-from-public/planning/`.
2. Partners and Documents passed their standalone acceptance. Workboard passed its list/board and issue areas, plus the project, review queue, Cycles, and Roadmap planning slices. It has **2 of 4 areas qualified and about 75% verified weight**.
3. Workboard **0.2.54 installed at generation 99** on the original disposable preview. The operation preserved 32 sampled tables, four projects, 12 stages, 18 tasks and three cycles. The new saved-view table was empty. Dispatch reported ready at rollout exit. **Saved-view browser acceptance is still pending.** [Rollout receipt](evidence/G7/20261130-meridian-workboard-saved-views-01/handoff-receipt.json) · [Exact build](evidence/G7/20261130-meridian-workboard-saved-views-01/candidate-build.json)
4. After saved-view acceptance, finish Workboard linked files, including Documents → Create task with an authorized pinned version, and run the final app qualification before moving to Pages. The optional Task files app already has current-provider read and pin logic. [Linked files plan](meridian-app-parity.md#workboard-linked-files)

## Restore source on the other machine

The transfer kit contains a platform bundle, nine independent app bundles, the pinned Meridian Bootstrap reference bundle, the two local planning files, and selected qualification evidence. Check its `SHA256SUMS` and `manifest.json` before restoring.

The platform bundle is incremental from `69cff6d405d8df1ca66399cc61f24004150329bf` on `upstream/platform/r1`. Get that history from the existing remote. Verify the bundle from inside the checkout, then fetch its `platform/r1` ref into a local branch. Use an empty destination or a distinct branch if you already have work on the other machine.

```powershell
$kit = 'D:/transfer/modular-platform-handoff'
git clone --filter=blob:none --single-branch --branch platform/r1 https://github.com/bukh-sal/odoo.git modular_platform
Set-Location modular_platform
git bundle verify "$kit/platform-r1.bundle"
git fetch "$kit/platform-r1.bundle" refs/heads/platform/r1:refs/heads/codex/machine-handoff-2026-12-01
git switch codex/machine-handoff-2026-12-01
Add-Content .git/info/exclude '/applications/external/'
New-Item -ItemType Directory -Path applications/external -Force | Out-Null
$manifest = Get-Content "$kit/manifest.json" -Raw | ConvertFrom-Json
foreach ($app in $manifest.applications) {
    $destination = "applications/external/$($app.name)"
    if (Test-Path $destination) { throw "Destination exists: $destination" }
    git clone --branch $app.branch "$kit/$($app.bundle)" $destination
    if ($LASTEXITCODE -ne 0 -or (git -C $destination rev-parse HEAD) -ne $app.commit) {
        throw "App restore differs from the manifest: $destination"
    }
}
```

The app checkouts are separate repositories, as required by the `deploy/application-inputs/` package descriptors. The branch labels in the table identify the commits in the kit.

| App directory | Branch | Commit | Source version |
| --- | --- | --- | --- |
| `customer_quotes` | `main` | `363da2c8a186` | 0.1.5 |
| `delivery` | `main` | `0ce15f8f4ee8` | 0.1.15 |
| `documents` | `codex/pp02-documents` | `a7f13622db9e` | 0.1.48 |
| `handoffs` | `main` | `5ea3c7bad688` | 0.1.2 |
| `pages` | `codex/pages` | `b9b5a2f8327c` | 0.1.35 |
| `partners` | `main` | `3f0a9a72b5e8` | 0.1.60 |
| `quotes` | `main` | `920a1dfd60a9` | 0.1.8 |
| `taskfiles` | `codex/pp02-taskfiles` | `2e8fa0da9dc5` | 0.1.12 |
| `workboard` | `main` | `cd0eabffb512` | 0.2.54 |

Copy the contents of `carry/.local/` into the restored platform's `.local/` directory. Review any files already present there before merging. Keep the transfer archive private because it contains the local planning specification.
Use the reference checkout at `cdea6d48063f4af4c076d42e4fe6309609bb7dd3`. Its bundled branch is `codex/installed-adoption-reference-2026-11-29`. Install its locked dependencies with `npm ci` and start its Vite preview on port 5174. The installed product and reference run separately.

## First executable check

The kit transfers source and evidence. The original Docker database, operator journal, credentials, catalog and machine paths stay on the original computer. The original port 18758 was closed during handoff. If that exact preview remains available, check current Docker and dispatch state and reconcile against its saved receipt before using it. For a different computer, create a fresh operator workspace and an unused loopback port. Use [the release kit's fresh fixture process](release-kit.md), [the developer guide](developer-guide.md), and [the operator runbooks](operator-runbooks.md). Build with the tracked [Meridian preview policy](../deploy/distribution-r1-clean-meridian-carryover-probe.json). Import the freshly reviewed artifacts and follow the exact-hash approval for the new target. The old image digest and operation receipt identify what was tested on the original machine.

On the old preview, the saved-view scenario uses WB-8 and `Cycle comparison fixtures`. On a fresh preview, create one workspace with two distinct users including the operator and an Arabic user. Create a populated project with five open issues in an Unclassified `To do` stage, with all five authored by the operator and at least one assigned to the second user. Leave another open issue outside that stage so Active has a result. Put one existing label on just one issue and use that issue's public key. Keep the operator's saved-view list empty at the start.

Run the checked-in [browser qualification](../tools/qualification/meridian/saved-views-browser.mjs) with Node 24 and Edge. The protected site directory holds `state.json`, `fixtures.json` with workspace `A` and users `operator` and `alice`, and local `account-passwords.json`. These files are created or supplied on the target computer. Do not put them in Git.

```powershell
$env:MP_MERIDIAN_REFERENCE_DIR = 'D:/work/meridian-bootstrap'
$env:MP_MERIDIAN_SITE_DIR = 'D:/work/modular_platform/.local/new-preview/private/site'
$env:MP_MERIDIAN_SAMPLE_TASK_KEY = 'WB-8'
$env:MP_MERIDIAN_SAMPLE_PROJECT = 'Cycle comparison fixtures'
$env:MP_MERIDIAN_EVIDENCE_DIR = '.local/qualification/saved-views-browser'
node tools/qualification/meridian/saved-views-browser.mjs
```

The test writes real synthetic saved views and classifies the test stage. Check `saved-views-observed-writes.json` and the live record before retrying a partial run. The test records intent before mutations. Review the matched desktop light and dark captures and the shared Arabic board. Recheck Roadmap label truncation and sticky scroll after this build.

The source handoff ran 25 Python and 51 JavaScript Workboard tests and checked the portable browser script's syntax. Browser acceptance begins at the step above. [Release evidence and progress](meridian-app-parity.md#saved-views-and-workflow-groups)
