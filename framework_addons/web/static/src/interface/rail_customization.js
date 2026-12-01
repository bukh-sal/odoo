import { Component, onWillUnmount, useState } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { Dialog } from "@web/core/dialog/dialog";
import { Icon } from "@web/interface/icon";
import { railAppId } from "@web/interface/rail_preferences";

/** A local preference editor, not an app catalog or access editor. */
export class RailCustomization extends Component {
    static template = "web.interface.RailCustomization";
    static components = { Dialog, Icon };
    static props = { apps: Array, pins: [Array, {value: null}], onSave: Function, close: Function };
    setup() {
        onWillUnmount(() => { this.destroyed = true; });
        const available = new Set(this.props.apps.map(railAppId));
        this.state = useState({ ids: (this.props.pins === null ? this.props.apps.map(railAppId) : this.props.pins)
            .filter(id => id && available.has(id)), defaults: this.props.pins === null, error: "", busy: false, dragged: null, drop: null, announcement: "" });
    }
    get title() { return _t("Customize sidebar"); }
    get rows() {
        const map = new Map(this.props.apps.map(app => [railAppId(app), app]));
        return [...this.state.ids.map(id => map.get(id)).filter(Boolean),
            ...this.props.apps.filter(app => !this.state.ids.includes(railAppId(app)))];
    }
    id(app) { return railAppId(app); }
    selected(app) { return this.state.ids.includes(this.id(app)); }
    dragLabel(app) { return _t("Reorder %s", app.name); }
    reorder(appId, to) {
        const ids = this.state.ids.slice();
        const from = ids.indexOf(appId);
        if (this.state.busy || from < 0 || from === to || to < 0 || to >= ids.length) return;
        ids.splice(from, 1);
        ids.splice(to, 0, appId);
        this.state.defaults = false;
        this.state.ids = ids;
        const app = this.props.apps.find(item => railAppId(item) === appId);
        this.state.announcement = _t("%s, position %s of %s.", app.name, to + 1, ids.length);
    }
    onReorderKey(event, app) {
        if (!["ArrowUp", "ArrowDown", "Home", "End"].includes(event.key)) return;
        event.preventDefault();
        const id = this.id(app);
        const from = this.state.ids.indexOf(id);
        const to = event.key === "Home" ? 0 : event.key === "End" ? this.state.ids.length - 1 :
            from + (event.key === "ArrowUp" ? -1 : 1);
        const handle = event.currentTarget;
        this.reorder(id, to);
        requestAnimationFrame(() => {
            if (handle.isConnected && document.activeElement === document.body) handle.focus();
        });
    }
    startDrag(event, app) {
        if (this.state.busy || !this.selected(app)) { event.preventDefault(); return; }
        this.state.dragged = this.id(app);
        event.dataTransfer.effectAllowed = "move";
        event.dataTransfer.setData("text/plain", this.state.dragged);
    }
    dragOver(event, app) {
        if (!this.state.dragged || !this.selected(app)) return;
        event.preventDefault();
        event.dataTransfer.dropEffect = "move";
        this.state.drop = this.id(app);
    }
    drop(event, app) {
        if (!this.state.dragged || !this.selected(app)) return;
        event.preventDefault();
        this.reorder(this.state.dragged, this.state.ids.indexOf(this.id(app)));
        this.endDrag();
    }
    endDrag() {
        this.state.dragged = null;
        this.state.drop = null;
    }
    toggle(app) {
        if (this.state.busy) return;
        const id = this.id(app); if (!id) return;
        this.state.defaults = false;
        this.state.ids = this.selected(app) ? this.state.ids.filter(item => item !== id) : [...this.state.ids, id];
    }
    reset() {
        if (this.state.busy) return;
        this.state.defaults = true; this.state.ids = this.props.apps.map(railAppId).filter(Boolean);
    }
    async save() {
        if (this.state.busy || this.destroyed) return false;
        this.state.busy = true; this.state.error = "";
        try {
            const saved = await this.props.onSave(this.state.defaults ? null : this.state.ids.slice());
            if (this.destroyed) return false;
            if (saved !== true) {
                this.state.error = _t("Sidebar preferences could not be saved in this browser. Your choices are still here.");
                return false;
            }
            this.props.close(); return true;
        } catch {
            if (!this.destroyed) this.state.error = _t("Sidebar preferences could not be saved in this browser. Your choices are still here.");
            return false;
        } finally { if (!this.destroyed) this.state.busy = false; }
    }
}
