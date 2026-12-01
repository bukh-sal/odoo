import { Component, onError, useEffect, useExternalListener, useRef, useState, useSubEnv } from "@odoo/owl";
import { browser } from "@web/core/browser/browser";
import { useBus, useService } from "@web/core/utils/hooks";
import { registry } from "@web/core/registry";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";
import { ErrorHandler } from "@web/core/utils/components";
import { UserMenu } from "@web/webclient/user_menu/user_menu";
import { appearanceItem } from "@web/webclient/user_menu/user_menu_items";
import { cookie } from "@web/core/browser/cookie";
import { clearUncommittedChanges } from "@web/webclient/actions/action_service";
import { user } from "@web/core/user";
import { _t } from "@web/core/l10n/translation";
import { PageHeader } from "@web/interface/page_header";
import { StatusMessage } from "@web/interface/status_message";
import { Icon, iconName } from "@web/interface/icon";
import { useContextPreference } from "@web/interface/context_preference";
import { ContextNav, contextTone } from "@web/interface/context_nav";
import { useRailPreferences, railAppId } from "@web/interface/rail_preferences";
import { RailCustomization } from "@web/interface/rail_customization";
import { WorkspaceHelp } from "@web/interface/workspace_help";
import { session } from "@web/session";
import { WORKSPACE_HOME, recentWorkspaceApps, rememberWorkspaceApp, workspaceHomeKey } from "./workspace_home";

/** A failed optional app context leaves its normal authorized pages reachable. */
export class ContextContributionBoundary extends Component {
    static template = "web.Shell.ContextContribution";
    static components = { ContextNav };
    static props = { Component: Function, componentProps: Object };
    setup() {
        this.state = useState({failed:false});
        onError(() => { this.state.failed = true; });
    }
}

/** Presentation over the existing menu/action services and their leave lifecycle. */
export class Shell extends Component {
    static template = "web.Shell";
    static components = { Dropdown, DropdownItem, ErrorHandler, UserMenu, PageHeader, StatusMessage, Icon, ContextNav, ContextContributionBoundary };
    static props = { slots: Object };

    setup() {
        this.menu = useService("menu");
        this.action = useService("action");
        this.command = useService("command");
        this.ui = useService("ui");
        this.dialog = useService("dialog");
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.language = useState({ options: null, loading: false, changing: false, failed: false });
        this.appearance = appearanceItem(this.env);
        this.state = useState({ revision: 0, contextOpen: false, showAllApps: false });
        useSubEnv({ interfaceContextTarget: ".mp-shell-context-controls", customizeAppRail: () => this.openRailSettings() });
        this.railPreference = useRailPreferences(() => this.apps);
        this.contextPreference = useContextPreference(() => this.current?.pluginID);
        this.contextTrigger = useRef("contextTrigger");
        this.context = useRef("context");
        useEffect(() => {
            if (this.state.contextOpen) this.context.el?.focus();
        }, () => [this.state.contextOpen]);
        useEffect(() => {
            if (!this.ui.isSmall) this.state.contextOpen = false;
            if (this.focusContextTrigger || (this.contextCollapsed && this.context.el?.contains(document.activeElement))) {
                this.contextTrigger.el?.focus();
                this.focusContextTrigger = false;
            }
        }, () => [this.ui.isSmall, this.contextCollapsed]);
        useBus(this.env.bus, "MENUS:APP-CHANGED", () => this.state.revision++);
        useBus(this.env.bus, "ACTION_MANAGER:UI-UPDATED", () => {
            this.state.revision++;
            this.state.contextOpen = false;
            if (!this.blocked && this.current) {
                rememberWorkspaceApp(this.recentStorage, this.homeKey, this.current);
            }
        });
        useBus(registry.category("systray"), "UPDATE", () => this.state.revision++);
        useExternalListener(window, "focus", () => this.menu.reload());
    }

    get apps() { return this.menu.getApps(); }
    get pinnedApps() { return this.railPreference.apps; }
    get pickerApps() {
        if (this.state.showAllApps) return this.apps;
        const pinned = new Set(this.pinnedApps.map(railAppId));
        return this.apps.filter(app => !pinned.has(railAppId(app)));
    }
    resetAppPicker() { this.state.showAllApps = false; }
    toggleAppPickerScope() { this.state.showAllApps = !this.state.showAllApps; }
    get homeKey() {
        return this.menu.workspaceScoped && workspaceHomeKey(user.userId, session.db,
            new URLSearchParams(browser.location.search).get("workspace"));
    }
    get homeActive() { return this.action?.currentController?.action?.tag === WORKSPACE_HOME; }
    get recentStorage() {
        try { return browser.sessionStorage; } catch { return null; }
    }
    get recentApps() { return recentWorkspaceApps(this.recentStorage, this.homeKey, this.apps); }
    openHome() {
        if (!this.homeKey) return this.reopenWorkspace();
        if (!this.homeActive) return this.action.doAction(WORKSPACE_HOME, { clearBreadcrumbs: true });
    }
    openHelp() {
        this.dialog.add(WorkspaceHelp, {onCommands: () => this.openCommands(),
            onCustomize: this.blocked ? undefined : () => this.openRailSettings()});
    }
    openRailSettings() {
        if (this.blocked) return false;
        this.dialog.add(RailCustomization, {
            apps: this.apps, pins: this.railPreference.pins,
            onSave: value => {
                if (this.blocked) return false;
                const available = new Set(this.apps.map(railAppId));
                return this.railPreference.save(value === null ? null : value.filter(id => available.has(id)));
            },
        });
        return true;
    }
    get workspaceTitle() { return _t("Your workspace"); }
    get noAppsTitle() {
        return this.apps.length ? _t("Choose a page to continue") : _t("No applications available in this workspace");
    }
    get noAppsDescription() {
        return this.apps.length ? _t("Open an application from the sidebar, All apps, or search.") :
            _t("Background jobs and account options remain available from the workspace menu.");
    }
    get emptyChooserLabel() {
        return this.menu.unavailable ? _t("Applications unavailable. Reload to try again.") : _t("No applications available in this workspace.");
    }
    get current() {
        if (this.homeActive) return undefined;
        const app = this.menu.getCurrentApp();
        return this.apps.find(item => item.id === app?.id);
    }
    get nativeContext() {
        return !this.blocked && this.current && !registry.category("shell_context").contains(this.action.currentController?.action?.tag);
    }
    get blocked() { return this.menu.unavailable || (!this.homeActive && this.menu.currentAppUnavailable); }
    get emptyCanvas() { return !this.current && !this.action.currentController; }
    get sections() { return this.current ? this.menu.getMenuAsTree(this.current.id).childrenTree : []; }
    contextPresentation(app) {
        const providers = registry.category("context_navigation");
        const entry = app?.pluginID && providers.contains(app.pluginID) ? providers.get(app.pluginID) : null;
        return { Component: entry?.Component?.prototype instanceof Component ? entry.Component : null,
            tone: contextTone(entry?.tone) };
    }
    get contextProvider() { return this.contextPresentation(this.current); }
    get contextProviderProps() {
        return {groups:this.contextGroups, contextTitle:this.current.name,
            onNavigate:(item,event) => this.selectContext(item,event), revision:this.state.revision,
            workspaceId:new URLSearchParams(browser.location.search).get("workspace") || ""};
    }
    get contextGroups() {
        if (!this.current) return [];
        const item = menu => {
            const children = (menu.childrenTree || []).map(item).filter(Boolean);
            if (!menu.actionID && !children.length) return null;
            return { id: "menu-" + menu.id, label: menu.name,
                ...(menu.actionID ? {href: this.href(menu)} : {}),
                icon: menu.contextIcon || (menu.actionID ? "file-text" : "folder"),
                current: this.active(menu) === "page", children, menu };
        };
        return [{id: "native-navigation", items: [
            {id: "root-" + this.current.id, label: _t("Overview"),
                href: this.href(this.current), icon: this.icon(this.current),
                current: this.active(this.current) === "page", menu: this.current},
            ...this.sections.map(item).filter(Boolean),
        ]}];
    }
    selectContext(item, event) { return this.select(event, item.menu); }
    get utilities() {
        return registry.category("systray").getEntries()
            .filter(([key]) => key !== "burger_menu" &&
                (key !== "SwitchCompanyMenu" || user.allowedCompaniesWithAncestors.length > 1))
            .filter(([, item]) => item.Component !== UserMenu && (!item.isDisplayed || item.isDisplayed(this.env)))
            .map(([key, item]) => ({ key, ...item })).reverse();
    }
    get darkAppearance() { return cookie.get("color_scheme") === "dark"; }
    get appearanceLabel() { return this.appearance.description; }
    get currentLanguage() { return user.context.lang; }
    async loadLanguages() {
        if (this.language.options || this.language.loading) return;
        this.language.loading = true;
        this.language.failed = false;
        try {
            this.language.options = await this.orm.call("res.lang", "get_installed");
        } catch {
            this.language.failed = true;
        } finally {
            this.language.loading = false;
        }
    }
    async chooseLanguage(code) {
        if (code === this.currentLanguage || this.language.changing ||
            !this.language.options?.some(([option]) => option === code)) return;
        this.language.changing = true;
        try {
            if (!(await clearUncommittedChanges(this.env))) return;
            await this.orm.write("res.users", [user.userId], { lang: code });
            browser.location.reload();
        } catch {
            this.notification.add(_t("The language could not be changed. Check your connection and try again."), { type: "warning" });
        } finally {
            this.language.changing = false;
        }
    }
    toggleAppearance() { return this.appearance.callback(); }
    get workspaceUtilities() { return this.utilities.filter(item => item.region === "workspace"); }
    get trailingUtilities() { return this.utilities.filter(item => item.region !== "workspace"); }
    icon(app) {
        return iconName(app.appIcon);
    }
    appTone(app) {
        const { tone } = this.contextPresentation(app);
        if (tone !== "neutral") return tone;
        switch (this.icon(app)) {
            case "users": return "amber";
            case "file-text": return "blue";
            case "folder": return "slate";
            case "list-checks": return "violet";
            case "list-tree": return "green";
            default: return tone;
        }
    }
    href(menu) {
        const path = menu.actionPath || "action-" + menu.actionID;
        const workspace = new URLSearchParams(browser.location.search).get("workspace");
        return "/odoo/" + encodeURIComponent(path) + (workspace ? "?workspace=" + encodeURIComponent(workspace) : "");
    }
    async select(event, menu) {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.button) return;
        event.preventDefault();
        await this.menu.selectMenu(menu);
    }
    active(menu) {
        return menu.actionID === this.action.currentController?.action?.id ? "page" : undefined;
    }
    openCommands() { this.command.openMainPalette(); }
    reopenWorkspace() {
        const workspace = new URLSearchParams(browser.location.search).get("workspace");
        browser.open("/odoo" + (workspace ? "?workspace=" + encodeURIComponent(workspace) : ""), "_blank", "noopener");
    }
    get contextCollapsed() { return !this.ui.isSmall && this.contextPreference.collapsed; }
    get contextExpanded() { return this.ui.isSmall ? this.state.contextOpen : !this.contextPreference.collapsed; }
    get contextToggleLabel() {
        return this.contextExpanded ? _t("Collapse %s navigation", this.current?.name || "") : _t("Expand %s navigation", this.current?.name || "");
    }
    toggleContext() {
        if (this.ui.isSmall) this.state.contextOpen = !this.state.contextOpen;
        else {
            this.focusContextTrigger = true;
            this.contextPreference.toggle();
        }
    }
    closeContext(event) {
        if (event.key === "Escape" && !event.defaultPrevented && this.state.contextOpen) {
            event.preventDefault();
            event.stopPropagation();
            this.state.contextOpen = false;
            this.contextTrigger.el?.focus();
        }
    }
    handleItemError(error) { throw error; }
}
