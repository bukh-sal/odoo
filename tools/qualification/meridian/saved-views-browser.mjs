import assert from 'node:assert/strict';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { resolve, sep } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

function requiredPath(key) {
    const value = process.env[key];
    assert.ok(value, 'Set ' + key + ' before running the disposable qualification');
    return resolve(value);
}

const reference = requiredPath('MP_MERIDIAN_REFERENCE_DIR');
const { chromium } = createRequire(resolve(reference, 'package.json'))('playwright');
const site = pathToFileURL(requiredPath('MP_MERIDIAN_SITE_DIR') + sep);
const evidence = pathToFileURL((process.env.MP_MERIDIAN_EVIDENCE_DIR
    ? resolve(process.env.MP_MERIDIAN_EVIDENCE_DIR)
    : resolve('.local/qualification/saved-views-browser')) + sep);
await mkdir(evidence, { recursive: true });
const read = async name => JSON.parse(await readFile(new URL(name + '.json', site), 'utf8'));
const [{ url }, fixtures, passwords] = await Promise.all([read('state'), read('fixtures'), read('account-passwords')]);
const preview = new URL(url);
assert.equal(preview.protocol, 'http:');
assert.ok(preview.port && (preview.hostname === 'localhost' || preview.hostname === '127.0.0.1' || preview.hostname.endsWith('.localhost')),
    'Qualification requires an explicitly chosen disposable loopback preview');
const referenceURL = process.env.MP_MERIDIAN_REFERENCE_URL || 'http://127.0.0.1:5174';
const taskKey = process.env.MP_MERIDIAN_SAMPLE_TASK_KEY || 'WB-8';
const projectName = process.env.MP_MERIDIAN_SAMPLE_PROJECT || 'Cycle comparison fixtures';
const workspace = fixtures.workspaces.A.public_id;
const endpoint = '/api/v1/services/dev.local.workboard.work/';
const browser = await chromium.launch({ channel: 'msedge', args: ['--host-resolver-rules=MAP ' + new URL(url).hostname + ' 127.0.0.1'] });
const rootRoute = '/odoo/workboard?' + new URLSearchParams({ workspace, workboard_view: 'all' });
const exact = (scope, role, name) => scope.getByRole(role, { name, exact: true });
const work = page => page.locator('.wb-content[aria-label="Team work"]');
const title = (page, value) => work(page).locator('h1 > bdi').filter({ hasText: new RegExp('^' + RegExp.escape(value) + '$') });
const capture = (page, label) => page.screenshot({ path: fileURLToPath(new URL('saved-views-' + label + '.png', evidence)), animations: 'disabled' });
const out = (name, data, options = {}) => writeFile(new URL('saved-views-' + name + '.json', evidence), JSON.stringify(data, null, 2) + '\n', options);
const receipts = [];

async function login(actor, scheme, narrow = false) {
    const page = await browser.newPage({ viewport: narrow ? { width: 390, height: 844 } : { width: 1440, height: 900 }, hasTouch: narrow });
    page.setDefaultTimeout(15000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.context().addCookies([{ name: 'color_scheme', value: scheme, url }]);
    await page.goto(url + '/web/login?redirect=' + encodeURIComponent(rootRoute));
    await page.locator('input[name=login]').fill(fixtures.users[actor].login);
    await page.locator('input[name=password]').fill(passwords[actor]);
    await page.locator('button[type=submit]').click();
    try {
        await work(page).and(page.locator('[aria-busy=false]')).waitFor();
        assert.equal(new URL(page.url()).searchParams.get('workboard_view'), 'all');
        assert.equal(await page.getByRole('alert').count(), 0);
    } catch (error) {
        await out('load-diagnostic', { url: page.url(), errors, alerts: await page.getByRole('alert').allTextContents() });
        await capture(page, 'load-diagnostic');
        throw error;
    }
    return page;
}
async function call(page, method, input, mutation = false) {
    return page.evaluate(async ({ endpoint, workspace, method, input, mutation }) => {
        const headers = { 'X-MP-Workspace': workspace };
        headers['X-MP-Client-Release'] = (await (await fetch('/api/v1/client-release', { headers })).json()).data.token;
        const context = (await (await fetch('/api/v1/context?plugin_id=dev.local.workboard', { headers })).json()).data;
        const binding = context.bindings.find(item => item.alias === 'work');
        Object.assign(headers, { 'Content-Type': 'application/json', 'X-CSRFToken': context.csrf_token,
            'X-MP-Binding': binding.binding_id, 'X-MP-Client-Release': context.release.token });
        const response = await fetch(endpoint + method, { method: 'POST', headers, body: JSON.stringify({
            api_version: binding.api_version, request_id: crypto.randomUUID(), input,
            ...(mutation ? { idempotency_key: crypto.randomUUID() } : {}),
        }) });
        return { status: response.status, body: await response.json() };
    }, { endpoint, workspace, method, input, mutation });
}
async function save(page, method, action) {
    const [reply] = await Promise.all([page.waitForResponse(reply => reply.request().method() === 'POST'
        && new URL(reply.url()).pathname === endpoint + method), action()]);
    const input = reply.request().postDataJSON().input;
    const body = await reply.json();
    receipts.push({ method, status: reply.status(), input, body });
    await out('observed-writes', receipts);
    assert.ok(reply.ok(), JSON.stringify(body.error));
    return body.data;
}
async function post(page, method, input) {
    const reply = await call(page, method, input, true);
    receipts.push({ method, input, ...reply });
    await out('observed-writes', receipts);
    return reply;
}

async function data(page, method, input) {
    const result = await call(page, method, input);
    assert.equal(result.status, 200, JSON.stringify(result.body));
    return result.body.data;
}

const waitWork = page => work(page).and(page.locator('[aria-busy=false]')).waitFor();
const rowId = (page, id) => work(page).locator('[data-wb-task="' + id + '"]');

async function menu(page, choice) {
    await exact(work(page), 'button', 'View actions').click();
    const item = exact(page, 'menuitem', choice);
    await item.waitFor();
    return item;
}

async function applyLabel(page, label) {
    const trigger = exact(work(page), 'button', 'Filter by labels');
    await trigger.press('Enter');
    const panel = exact(page, 'dialog', 'Filter by labels');
    const finder = exact(panel, 'combobox', 'Search labels');
    await finder.fill(label.name);
    await exact(panel, 'option', label.name).waitFor();
    await finder.press('Enter');
    await exact(panel, 'option', label.name).and(page.locator('[aria-selected=true]')).waitFor();
    assert.equal(await panel.getByRole('option', { name: /^Create / }).count(), 0);
    await exact(panel, 'button', 'Apply filters').click();
    await panel.waitFor({ state: 'hidden' });
    await waitWork(page);
}

async function referenceComparison(overview, name, label, scheme) {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await page.goto(new URL('/#/tasks', referenceURL).href);
    await exact(page, 'button', 'Appearance').click();
    await page.getByText(scheme === 'dark' ? 'Dark' : 'Light', { exact: true }).click();
    await page.evaluate(async ({ overview, name, label }) => {
        const { useAppStore } = await import('/src/store/index.ts');
        const state = useAppStore.getState();
        const tenantId = state.currentTenantId;
        const template = state.tasks.find(task => task.tenantId === tenantId);
        const project = state.projects.find(project => project.tenantId === tenantId);
        const existing = state.savedViews.find(view => view.id === 'sv-tasks-triage');
        useAppStore.setState({
            savedViews: [{ ...existing, name, filters: { label: label.name } }],
            projects: overview.lists.map(item => ({ ...project, id: item.id, name: item.name })),
            tasks: overview.tasks.map(task => ({ ...template, id: task.id, key: task.key, title: task.name,
                labels: task.labels.map(label => label.name), projectId: task.list_id || undefined,
                status: task.done ? 'done' : 'todo', triage: undefined, canceled: false, dueAt: task.due_at || undefined })),
        });
    }, { overview, name, label });
    await page.evaluate(() => { location.hash = '/tasks/views/sv-tasks-triage'; });
    await exact(page, 'heading', name).waitFor();
    await page.getByText(taskKey, { exact: true }).last().waitFor();
    await capture(page, 'reference-matched-' + scheme);
    await page.close();
}

const initialName = 'Planning labels proof';
const renamed = 'Planning labels renamed';
let diagnostic;
try {
    const page = diagnostic = await login('operator', 'light');
    const overview = await data(page, 'snapshot', { view: 'all', limit: 100 });
    const marked = overview.tasks.find(task => task.key === taskKey);
    const comparison = overview.lists.find(list => list.name === projectName);
    assert.ok(marked && marked.labels.length === 1 && comparison);
    const label = marked.labels[0];
    const startingViews = await data(page, 'saved_view_list', {});
    assert.deepEqual(startingViews.views, []);
    await capture(page, 'all-light');
    await applyLabel(page, label);
    await rowId(page, marked.id).waitFor();
    assert.deepEqual((await data(page, 'snapshot', { view: 'all', limit: 100, label_ids: [label.id] })).tasks.map(task => task.id), [marked.id]);
    await out('intent', { initialName, renamed, task: marked.id, label: label.id, project: comparison.id }, { flag: 'wx' });

    await exact(work(page), 'button', 'Save view').click();
    const editor = exact(page, 'dialog', 'Save view');
    const entered = exact(editor, 'textbox', 'View name');
    await entered.fill(initialName);
    await page.mouse.click(1114, 590);
    await exact(exact(page, 'dialog', 'Discard this view draft?'), 'button', 'Keep editing').click();
    assert.equal(await entered.inputValue(), initialName);
    const created = await save(page, 'saved_view_change', () => exact(editor, 'button', 'Save view').click());
    assert.deepEqual(created.view.parameters.label_ids, [label.id]);
    await title(page, initialName).waitFor();
    const viewPath = new URL(page.url());
    assert.equal(viewPath.searchParams.get('workboard_savedView'), created.id);
    await capture(page, 'private-list-light');
    const privateDark = await login('operator', 'dark');
    await privateDark.goto(viewPath.href);
    await title(privateDark, initialName).waitFor();
    await rowId(privateDark, marked.id).waitFor();
    await capture(privateDark, 'private-list-dark');
    await privateDark.close();
    await page.reload();
    await title(page, initialName).waitFor();
    await rowId(page, marked.id).waitFor();

    await (await menu(page, 'Rename view')).click();
    const renameDialog = exact(page, 'dialog', 'Rename view');
    await exact(renameDialog, 'textbox', 'View name').fill(renamed);
    const nameSaved = await save(page, 'saved_view_change', () => exact(renameDialog, 'button', 'Save view').click());
    assert.equal(nameSaved.view.name, renamed);
    await title(page, renamed).waitFor();
    await exact(work(page), 'searchbox', 'Search tasks').fill(marked.key);
    await page.waitForURL(next => next.searchParams.get('workboard_query') === marked.key);
    await exact(work(page), 'button', 'Board').click();
    await work(page).locator('.wb-card [data-wb-task="' + marked.id + '"]').waitFor();
    const boardSaved = await save(page, 'saved_view_change', () => exact(work(page), 'button', 'Save view changes').click());
    assert.equal(boardSaved.view.parameters.query, marked.key);
    assert.equal(boardSaved.view.parameters.layout, 'board');
    assert.deepEqual(boardSaved.view.parameters.label_ids, [label.id]);
    const stale = await post(page, 'saved_view_change', {action: 'update', id: created.id,
        expected_revision: created.view.revision, name: 'Rejected old title'});
    assert.equal(stale.status, 409, JSON.stringify(stale.body));
    assert.equal(stale.body.error.details.field, 'saved_view_revision');
    await page.reload();
    await title(page, renamed).waitFor();
    await work(page).locator('.wb-card [data-wb-task="' + marked.id + '"]').waitFor();
    assert.equal(await work(page).locator('.wb-card').count(), 1);
    await capture(page, 'private-board-light');

    await page.evaluate(() => {
        Object.defineProperty(navigator.clipboard, 'writeText', { configurable: true, value: async text => { window.__wbCopiedHref = text; } });
    });
    await (await menu(page, 'Copy filter link')).click();
    const shared = await page.waitForFunction(() => window.__wbCopiedHref).then(handle => handle.jsonValue());
    const sharedParams = new URL(shared).searchParams;
    assert.equal(sharedParams.has('workboard_savedView'), false);
    assert.equal(sharedParams.get('workboard_labels'), label.id);
    assert.equal(sharedParams.get('workboard_query'), marked.key);
    assert.equal(sharedParams.get('workboard_layout'), 'board');
    assert.ok(!shared.includes(encodeURIComponent(renamed)));

    const other = diagnostic = await login('alice', 'dark', true);
    const visible = await data(other, 'saved_view_list', { id: created.id });
    assert.deepEqual(visible.views, []);
    const refused = await call(other, 'saved_view_change', { action: 'remove', id: created.id, expected_revision: boardSaved.view.revision }, true);
    assert.equal(refused.status, 404, JSON.stringify(refused.body));
    await other.goto(shared);
    await waitWork(other);
    await work(other).locator('.wb-card [data-wb-task="' + marked.id + '"]').waitFor();
    assert.equal(await title(other, renamed).count(), 0);
    assert.equal(await work(other).locator('.wb-card').count(), 1);
    assert.equal(await other.locator('html').getAttribute('dir'), 'rtl');
    assert.ok(await other.evaluate(() => document.documentElement.scrollWidth <= 390));
    assert.ok((await exact(work(other), 'button', 'Filter by labels').boundingBox()).height >= 44);
    await capture(other, 'shared-board-dark-rtl');
    const foreignPrivateLink = new URL(shared);
    foreignPrivateLink.searchParams.set('workboard_savedView', created.id);
    await other.goto(foreignPrivateLink.href);
    await waitWork(other);
    await other.getByText('Showing the filters from this link.', { exact: true }).waitFor();
    assert.equal(await title(other, renamed).count(), 0);
    assert.equal(await rowId(other, marked.id).count(), 1);
    assert.equal((await data(page, 'saved_view_list', { id: created.id })).views[0].name, renamed);

    diagnostic = page;
    await (await menu(page, 'Remove view')).click();
    const removeDialog = exact(page, 'dialog', 'Remove ' + renamed + '?');
    const removed = await save(page, 'saved_view_change', () => exact(removeDialog, 'button', 'Remove view').click());
    assert.equal(removed.view, null);
    await page.reload();
    await waitWork(page);
    assert.deepEqual((await data(page, 'saved_view_list', { id: created.id })).views, []);
    assert.equal(await title(page, renamed).count(), 0);

    await exact(work(page), 'button', 'Clear filters').first().click();
    await waitWork(page);
    const sidebar = page.locator('.mp-context-sidebar, .wb-sidebar');
    await exact(sidebar, 'button', projectName).click();
    await exact(work(page), 'button', 'Edit stage To do').waitFor();
    const sampleBefore = await data(page, 'snapshot', { view: 'all', limit: 100, list_id: comparison.id, sort: 'board' });
    const stage = sampleBefore.stages.find(stage => stage.list_id === comparison.id && stage.name === 'To do');
    assert.equal(stage.workflow_phase, 'unspecified');
    const openTasks = sampleBefore.tasks.filter(task => task.stage_id === stage.id);
    assert.equal(openTasks.length, 5);
    await exact(work(page), 'button', 'Edit stage To do').click();
    const stageDialog = exact(page, 'dialog', 'Edit stage');
    await stageDialog.getByRole('combobox', { name: 'Workflow group', exact: true }).selectOption('backlog');
    await save(page, 'update', () => exact(stageDialog, 'button', 'Save changes').click());
    await waitWork(page);
    const sampleAfter = await data(page, 'snapshot', { view: 'all', limit: 100, list_id: comparison.id, sort: 'board' });
    assert.deepEqual(sampleAfter.tasks, sampleBefore.tasks);
    const after = sampleAfter.stages.find(row => row.id === stage.id);
    assert.deepEqual([after.name, after.sequence, after.workflow_phase], [stage.name, stage.sequence, 'backlog']);
    await exact(sidebar, 'button', 'Backlog').click();
    await title(page, 'Backlog').waitFor();
    await waitWork(page);
    const backlog = (await data(page, 'snapshot', { view: 'backlog', limit: 100 })).tasks;
    assert.deepEqual(new Set(backlog.map(task => task.id)), new Set(openTasks.map(task => task.id)));
    await capture(page, 'backlog-light');
    await exact(sidebar, 'button', 'Active').click();
    await title(page, 'Active').waitFor();
    await waitWork(page);
    const active = (await data(page, 'snapshot', { view: 'active', limit: 100 })).tasks;
    assert.ok(active.length && !active.some(task => task.done || backlog.some(row => row.id === task.id)));
    await exact(sidebar, 'button', 'Created by me').click();
    await title(page, 'Created by me').waitFor();
    await waitWork(page);
    const createdBy = (await data(page, 'snapshot', { view: 'created', limit: 100 })).tasks;
    assert.ok(createdBy.some(task => openTasks.some(row => row.id === task.id) && task.assignee_id === fixtures.users.alice.principal_id));
    const aliceAuthored = (await data(other, 'snapshot', { view: 'created', limit: 100 })).tasks;
    assert.ok(!aliceAuthored.some(task => openTasks.some(row => row.id === task.id)));
    await out('results', { created: created.id, revisions: [created.view.revision, nameSaved.view.revision, boardSaved.view.revision],
        keptDirtyName: true, label: label.id, listAndBoard: true, stale: stale.status, sharedContainsOnlyExplicitFilters: true,
        unauthorized: refused.status, renamed, removed: true, stage: { id: stage.id, originalSequence: stage.sequence, workflow: after.workflow_phase },
        preservedTasks: sampleAfter.tasks.length, backlog: backlog.length, active: active.length, creatorVerified: true });
    await out('matched-fixture', { overview, name: initialName, label });
    diagnostic = null;
    for (const scheme of ['light', 'dark']) await referenceComparison(overview, initialName, label, scheme);
} catch (error) {
    if (diagnostic) {
        await capture(diagnostic, 'failure');
        await out('failure', { url: diagnostic.url(), alerts: await diagnostic.getByRole('alert').allTextContents(), failure: error.message });
    }
    throw error;
} finally {
    await browser.close();
}
