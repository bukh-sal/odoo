import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { test } from "node:test";

const file = new URL("../framework_addons/web/static/src/interface/searchable_picker.js", import.meta.url);
const source = (await readFile(file, "utf8")).replace(/^import .*;\r?\n/gm, "");
const { nextPickerOption, pickerCommand, scrollPickerOption, SearchableChoicePanel } = await import(
    "data:text/javascript," + encodeURIComponent(
        "const Component = class {}; const Icon = class {}; const xml = () => '';\n" + source
    )
);

test("both pickers can navigate independently of the text caret", () => {
    assert.equal(pickerCommand({ key: "ArrowDown" }), "next");
    assert.equal(pickerCommand({ key: "ArrowUp" }), "previous");
    assert.equal(pickerCommand({ key: "Enter" }), "select");
    assert.equal(pickerCommand({ key: "Escape" }), "close");
    assert.equal(pickerCommand({ key: "Enter", isComposing: true }), null);
    assert.equal(pickerCommand({ key: "Home" }), null);
    assert.equal(pickerCommand({ key: "ArrowRight" }), null);
    assert.equal(pickerCommand({ key: "ArrowUp", shiftKey: true }), null);
});

test("navigation wraps and recovers after the result list changes", () => {
    assert.equal(nextPickerOption(["a", "b"], "b", "next"), "a");
    assert.equal(nextPickerOption(["a", "b"], "a", "previous"), "b");
    assert.equal(nextPickerOption(["a", "b"], "stale", "previous"), "b");
    assert.equal(nextPickerOption(["", "b"], "b", "next"), "");
    assert.equal(nextPickerOption([], "b", "next"), null);
});

test("enter in a choice panel with no results cannot submit or select", () => {
    let prevented = false;
    let stopped = false;
    const panel = { activeId: undefined, select: () => assert.fail("unexpected selection") };
    SearchableChoicePanel.prototype.onKeydown.call(panel, {
        key: "Enter",
        preventDefault: () => prevented = true,
        stopPropagation: () => stopped = true,
    });
    assert.equal(prevented, true);
    assert.equal(stopped, true);
});

test("the active descendant keeps the same id when its result moves", () => {
    const activeId = Object.getOwnPropertyDescriptor(SearchableChoicePanel.prototype, "activeId").get;
    const optionIds = new Map([["owner", "picker-0"], ["reviewer", "picker-1"]]);
    const state = { active: "reviewer" };
    assert.equal(activeId.call({ optionIds, state, results: [{ id: "owner" }, { id: "reviewer" }] }), "picker-1");
    assert.equal(activeId.call({ optionIds, state, results: [{ id: "reviewer" }] }), "picker-1");
    assert.equal(activeId.call({ optionIds, state, results: [] }), undefined);
});

test("active-row scrolling changes only the supplied results container", () => {
    const results = { scrollTop: 50, getBoundingClientRect: () => ({ top: 10, bottom: 110 }) };
    scrollPickerOption(results, { getBoundingClientRect: () => ({ top: 104, bottom: 135 }) });
    assert.equal(results.scrollTop, 75);
    scrollPickerOption(results, { getBoundingClientRect: () => ({ top: -4, bottom: 20 }) });
    assert.equal(results.scrollTop, 61);
    scrollPickerOption(results, null);
    assert.equal(results.scrollTop, 61);
});
