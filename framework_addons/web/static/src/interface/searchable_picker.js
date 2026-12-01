import { Component, useEffect, useRef, useState, xml } from "@odoo/owl";
import { fuzzyLookup } from "@web/core/utils/search";
import { uniqueId } from "@web/core/utils/functions";
import { Icon } from "@web/interface/icon";

// Let the input handle editing shortcuts, composition, and Left/Right.
export function pickerCommand(event) {
    if (event.isComposing || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
        return null;
    }
    return { ArrowDown: "next", ArrowUp: "previous", Enter: "select", Escape: "close" }[
        event.key
    ] || null;
}

export function nextPickerOption(options, active, direction) {
    if (!options.length) {
        return null;
    }
    const index = options.indexOf(active);
    if (index < 0) {
        return direction === "next" ? options[0] : options.at(-1);
    }
    const offset = direction === "next" ? 1 : -1;
    return options[(index + offset + options.length) % options.length];
}

export function scrollPickerOption(results, option) {
    if (!option) {
        return;
    }
    const viewport = results.getBoundingClientRect();
    const row = option.getBoundingClientRect();
    if (row.top < viewport.top) {
        results.scrollTop += row.top - viewport.top;
    } else if (row.bottom > viewport.bottom) {
        results.scrollTop += row.bottom - viewport.bottom;
    }
}

/** A local, single-value picker. The owner supplies the choices and persists the selection. */
export class SearchableChoicePanel extends Component {
    static components = { Icon };
    static props = {
        choices: Array,
        value: String,
        label: String,
        searchLabel: String,
        emptyLabel: String,
        onSelect: Function,
        close: Function,
    };
    static template = xml`
        <div class="mp-picker-panel" role="dialog" t-att-aria-label="props.label">
            <div class="mp-picker-search">
                <Icon name="'search'" size="15"/>
                <input type="text" role="combobox" aria-autocomplete="list" aria-expanded="true"
                       autocomplete="off" t-att-aria-label="props.searchLabel" t-att-placeholder="props.searchLabel"
                       t-att-aria-controls="listId" t-att-aria-activedescendant="activeId"
                       t-ref="search" t-att-value="state.query" t-on-input="search" t-on-keydown="onKeydown"/>
            </div>
            <ul class="mp-picker-results list-unstyled mb-0" role="listbox" t-att-id="listId" t-att-aria-label="props.label" t-ref="results">
                <li t-foreach="results" t-as="choice" t-key="choice.id" t-att-id="optionIds.get(choice.id)"
                    role="option" t-att-aria-selected="choice.id === props.value ? 'true' : 'false'"
                    class="mp-picker-option" t-att-class="{ 'is-active': choice.id === state.active }"
                    t-on-mousedown.prevent="" t-on-click="() => this.select(choice.id)">
                    <span t-if="choice.initials" class="mp-choice-identity" aria-hidden="true" t-esc="choice.initials"/>
                    <Icon t-elif="choice.icon" name="choice.icon" size="14"/>
                    <span class="flex-grow-1 text-truncate" t-esc="choice.label"/>
                    <Icon t-if="choice.id === props.value" name="'check'" size="14"/>
                </li>
            </ul>
            <div t-if="!results.length" class="mp-picker-empty" role="status" t-esc="props.emptyLabel"/>
        </div>`;

    setup() {
        this.listId = uniqueId("mp-picker-results-");
        this.optionIds = new Map(this.props.choices.map((choice, index) => [choice.id, `${this.listId}-${index}`]));
        this.state = useState({
            query: "",
            active: this.props.choices.find((choice) => choice.id === this.props.value)?.id
                ?? this.props.choices[0]?.id ?? null,
        });
        this.searchRef = useRef("search");
        this.resultsRef = useRef("results");
        useEffect(() => {
            const search = this.searchRef.el;
            // The enclosing Popover must first capture the trigger for focus return.
            queueMicrotask(() => {
                if (search?.isConnected) {
                    search.focus({ preventScroll: true });
                }
            });
        }, () => []);
        useEffect(() => {
            const results = this.resultsRef.el;
            const option = this.activeId && results.ownerDocument.getElementById(this.activeId);
            scrollPickerOption(results, option);
        }, () => [this.state.active, this.state.query]);
    }

    get results() {
        return this.state.query
            ? fuzzyLookup(this.state.query, this.props.choices, (choice) => choice.label)
            : this.props.choices;
    }

    get activeId() {
        return this.results.some((choice) => choice.id === this.state.active)
            ? this.optionIds.get(this.state.active)
            : undefined;
    }

    search(event) {
        this.state.query = event.target.value;
        const results = this.results;
        this.state.active = results.find((choice) => choice.id === this.props.value)?.id
            ?? results[0]?.id ?? null;
    }

    select(id) {
        this.props.onSelect(id);
        this.props.close();
    }

    onKeydown(event) {
        const command = pickerCommand(event);
        if (!command) {
            return;
        }
        event.preventDefault();
        event.stopPropagation();
        if (command === "next" || command === "previous") {
            this.state.active = nextPickerOption(this.results.map((choice) => choice.id), this.state.active, command);
        } else if (command === "select") {
            if (this.activeId) {
                this.select(this.state.active);
            }
        } else {
            this.props.close();
        }
    }
}
