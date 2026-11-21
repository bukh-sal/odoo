import { Component, xml } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { session } from "@web/session";
import { WORKSPACE_HOME } from "./workspace_home";

// Use the normal action leave guards and history while the shell renders home
// from the same current navigation source as its application rail.
class WorkspaceHomeAction extends Component {
    static path = WORKSPACE_HOME;
    static displayName = _t("Workspace home");
    static template = xml`<div hidden="hidden"/>`;
    static props = ["*"];
}

if (session.mp_stock_profile) {
    registry.category("actions").add(WORKSPACE_HOME, WorkspaceHomeAction);
}
