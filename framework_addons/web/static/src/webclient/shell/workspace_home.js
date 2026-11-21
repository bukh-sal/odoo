import { railAppId, railPreferenceKey, readRailPins, writeRailPins } from "@web/interface/rail_preferences";

export const WORKSPACE_HOME = "workspace-home";
const RECENT_LIMIT = 5;

export function workspaceHomeKey(userId, database, workspace) {
    const scope = railPreferenceKey(userId, database, workspace);
    return scope ? "workspace-home:" + scope : null;
}

export function rememberWorkspaceApp(storage, key, app) {
    const id = railAppId(app);
    if (!key || !id) return false;
    const prior = readRailPins(storage, key) || [];
    const next = [id, ...prior.filter(item => item !== id)].slice(0, RECENT_LIMIT);
    if (prior.length === next.length && prior.every((item, index) => item === next[index])) return false;
    return writeRailPins(storage, key, next);
}

export function recentWorkspaceApps(storage, key, apps) {
    const available = new Map(apps.map(app => [railAppId(app), app]));
    return (readRailPins(storage, key) || []).slice(0, RECENT_LIMIT).map(id => available.get(id)).filter(Boolean);
}
