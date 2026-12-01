import { Component } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";

export class CustomGroupByItem extends Component {
    static template = "web.CustomGroupByItem";
    static components = { Dropdown, DropdownItem };
    static props = {
        fields: Array,
        onAddCustomGroup: Function,
    };

    get choices() {
        return this.props.fields
            .filter((field) => field.type !== "properties" && !field.isProperty)
            .map((field) => ({ label: field.string, value: field.name }));
    }
}
