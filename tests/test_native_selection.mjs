import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import test from 'node:test';
const root=new URL('../framework_addons/web/static/src/',import.meta.url);
const read=p=>readFile(new URL(p,root),'utf8');
const code=(await read('views/view_components/selection_box.js')).replace(/^import .*;\r?\n/gm,'').replace(/^export /gm,'');
const SelectionBox=new Function('Component','Icon',code+';return SelectionBox;')(class{},class{});

test('actual clear-selection callback uses native record/domain selection only',()=>{
    const calls=[],records=[1,2].map(id=>({selected:true,toggleSelection(value){calls.push([id,value]);this.selected=value;}}));
    const root={records,get selection(){return records.filter(r=>r.selected);},selectDomain:value=>calls.push(['domain',value])};
    const trigger={};
    const c=new SelectionBox();c.props={root,onClearFocus:anchor=>calls.push(['focus',anchor,c.nbSelected])};c.setup();assert.equal(c.nbSelected,2);
    c.onUnselectAll({currentTarget:trigger});assert.deepEqual(calls,[[1,false],[2,false],['domain',false],['focus',trigger,0]]);assert.equal(c.nbSelected,0);
});

test('native row selector names use rendered labels and fall back without reading hidden names',async()=>{
    const source=await read('views/list/list_renderer.js');
    const method=source.match(/^    getRowSelectionLabel\([^]*?^    }/m)[0];
    const Renderer=new Function('_t','return class {'+method+'}')((s,value)=>s.replace('%s',value));
    const renderer=new Renderer();
    renderer.getColumns=()=>[{type:'field',name:'name',invisible:false},{type:'field',name:'display_name',invisible:true}];
    renderer.evalInvisible=expr=>expr;
    const record={data:{name:'  Juniper Works  ',get display_name(){throw Error('hidden name read');}}};
    assert.equal(renderer.getRowSelectionLabel(record,0),'Select Juniper Works');
    record.data.name=' ';
    assert.equal(renderer.getRowSelectionLabel(record,5),'Select row 6');
    assert.equal(renderer.getRowSelectionLabel(record),'Select row');
    const template=await read('views/list/list_renderer.xml');
    assert.match(template,/ariaLabel\.translate="Select all rows on this page"/);
    assert.match(template,/ariaLabel="getRowSelectionLabel\(record, record_index\)"/);
    assert.match(await read('core/checkbox/checkbox.xml'),/t-att-aria-label="props\.ariaLabel"/);
});

test('native clear focus resolves inside the owning list and leaves a changed focus alone',async()=>{
    const source=await read('views/list/list_controller.js');
    const method=source.match(/^    focusAfterClearSelection\([^]*?^    }/m)[0];
    const Controller=new Function('return class {'+method+'}')();
    const c=new Controller(), trigger={}, focused=[];
    const input={getClientRects:()=>[{}],focus:()=>focused.push('page selector')};
    const renderer={querySelector:()=>input,getClientRects:()=>[{}],focus:()=>focused.push('list')};
    const root={ownerDocument:{activeElement:trigger},querySelector:()=>renderer};
    c.rootRef={el:root};
    c.focusAfterClearSelection(trigger);
    input.getClientRects=()=>[];
    c.focusAfterClearSelection(trigger);
    root.ownerDocument.activeElement={};
    c.focusAfterClearSelection(trigger);
    assert.deepEqual(focused,['page selector','list']);
});

test('actual domain/count semantics retain limited/grouped and page-selected behavior',()=>{
    const calls=[],root={records:[1,2],selection:[1,2],count:15,recordCount:8,isGrouped:false,isRecordCountTrustable:true,hasLimitedCount:true,selectDomain:value=>calls.push(value)};
    const c=new SelectionBox();c.props={root};c.setup();assert.equal(c.isPageSelected,true);assert.equal(c.nbTotal,15);assert.equal(c.hasLimitedCount,true);
    c.onSelectDomain();assert.deepEqual(calls,[true]);root.isGrouped=true;assert.equal(c.nbTotal,8);
    root.isDomainSelected=true;assert.equal(c.isDomainSelected,true);
    root.isGrouped=false;root.count=2;assert.equal(c.isPageSelected,false);
});

test('actual row class keeps semantic selection, independent editing/decorations and drag behavior',async()=>{
    const source=await read('views/list/list_renderer.js');
    const method=source.match(/^    getRowClass\([^]*?^    }/m)[0];
    const Renderer=new Function('evaluateBooleanExpr','return class {'+method+'}')((expr)=>expr===true);
    const r=new Renderer();r.props={archInfo:{decorations:[{condition:true,class:'text-danger'}]}};r.canResequenceRows=true;
    const result=r.getRowClass({selected:true,isInEdition:true});
    assert.match(result,/o_data_row_selected/);assert.match(result,/o_selected_row/);assert.match(result,/text-danger/);assert.match(result,/o_row_draggable/);
    assert.doesNotMatch(result,/table-info/);assert.doesNotMatch(r.getRowClass({selected:false,isInEdition:false}),/o_data_row_selected|o_selected_row/);
});

test('actual native display keeps query during selection and honors explicit author hiding',async()=>{
    const source=await read('views/list/list_controller.js');
    const method=source.match(/^    get display\([^]*?^    }/m)[0];
    const Producer=new Function('return class {'+method+'}')();
    const p=new Producer();p.hasSelectedRecords=true;p.collectionMeta='15 matching records';
    const flags={searchBar:true};p.props={display:{controlPanel:flags}};
    assert.equal(p.display.controlPanel.layoutActions,true);assert.equal(p.display.controlPanel.table,true);assert.deepEqual(flags,{searchBar:true});
    assert.equal(p.display.controlPanel.adaptToScroll, false);
    flags.adaptToScroll = true;
    assert.equal(p.display.controlPanel.adaptToScroll, true);
    flags.layoutActions=false;assert.equal(p.display.controlPanel.layoutActions,false);
    p.props.display.controlPanel=false;assert.equal(p.display,p.props.display);
});
