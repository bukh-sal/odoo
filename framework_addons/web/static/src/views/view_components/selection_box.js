import { Icon } from "@web/interface/icon";
import { Component } from "@odoo/owl";

export class SelectionBox extends Component {
    static components = { Icon };
    static template = "web.SelectionBox";
    static props = {
        root: { type: Object },
        onClearFocus: { type: Function, optional: true },
    };
    setup() {
        this.root = this.props.root;
    }
    get nbSelected() {
        return this.selectedRecords.length;
    }
    get nbTotal() {
        return this.root.isGrouped ? this.root.recordCount : this.root.count;
    }
    get hasLimitedCount() {
        return this.root.hasLimitedCount;
    }
    get isDomainSelected() {
        return this.root.isDomainSelected;
    }
    get isPageSelected() {
        return (
            this.nbSelected === this.root.records.length &&
            (!this.isRecordCountTrustable || this.nbTotal > this.selectedRecords.length)
        );
    }
    get isRecordCountTrustable() {
        return this.root.isRecordCountTrustable;
    }
    get selectedRecords() {
        return this.root.selection;
    }
    onUnselectAll(event) {
        this.selectedRecords.forEach((record) => {
            record.toggleSelection(false);
        });
        this.root.selectDomain(false);
        this.props.onClearFocus?.(event.currentTarget);
    }
    onSelectDomain() {
        this.root.selectDomain(true);
    }
}
