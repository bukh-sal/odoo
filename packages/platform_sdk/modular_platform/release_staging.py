"""Operator-owned image candidates and exact staged native release plans."""
import copy
from datetime import datetime,timezone
import os
from pathlib import Path
import re
from packaging.utils import canonicalize_name
from packaging.version import InvalidVersion, Version

from .contracts import load_json,plan_hash
from .deployment import DockerObserver,inspect_image
from .lifecycle_planning import installation_id, install_scope_spec, install_activation_targets
from .operator_os import OperatorError,OperationLocks,protect_directory,verify_private_directory
from .operator_store import _write_new
from .planning_cli import prepare_document
from .plans import check_bundle,data_digest,_display
from .native_scope import require_site_manifest
from .projection import runtime_inputs
from .resolution import binding_matches_scope, resolve_release
from .native_versions import PARSER_PATH,reviewed_transition


def validate_platform_deploy(base,runtime,descriptor):
    if base is None or descriptor['base_image_id']==descriptor['target_image_id']:
        raise OperatorError('Platform deploy requires independently observed base and distinct image')
    before,after=base['inventory'],runtime['inventory']
    if (before.get('artifacts')!=after.get('artifacts') or base['python_metadata']!=runtime['python_metadata']
            or base['python_lock_digest']!=runtime['python_lock_digest'] or before['native_addons']!=after['native_addons']
            or before['policy']!=after['policy'] or before.get('generated_patches',[])!=after.get('generated_patches',[])):
        raise OperatorError('Platform deploy cannot change package/Python/native inventory policy')
    manifests=base.get('native_manifests');new_manifests=runtime.get('native_manifests')
    if not manifests or not new_manifests or manifests.keys()!=new_manifests.keys():
        raise OperatorError('Platform deploy requires independently read native manifests')
    if any({key:value for key,value in manifest.items() if key!='assets'}!=
            {key:value for key,value in new_manifests[name].items() if key!='assets'} for name,manifest in manifests.items()):
        raise OperatorError('Platform deploy cannot change native manifest metadata beyond assets')
    old,new=before['files'],after['files']
    changed=sorted(name for name in old.keys()|new.keys() if old.get(name)!=new.get(name))
    if not changed:raise OperatorError('Platform deploy requires a concrete inventoried source change')
    packaged={item['addon'] for item in before.get('artifacts',{}).values()}
    platform={name for name in before['native_addons'] if name.startswith('mp_') and name not in packaged}
    allowed_prefixes=('packages/platform_sdk/','packages/contracts/',*(f'addons/{name}/static/' for name in platform))
    allowed_manifests={f'addons/{name}/__manifest__.py' for name in platform}
    if any(not name.startswith(allowed_prefixes) and name not in allowed_manifests for name in changed):
        raise OperatorError('Platform deploy includes native/upstream files requiring controlled migrations')
    return [{'path':name,'previous_sha256':old.get(name),'target_sha256':new.get(name)} for name in changed]


CORE_ADDONS=frozenset({'web','mp_compat','mp_identity','mp_core','mp_shell'})
CORE_VERSION=r'19\.0\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)'
# Observed D02 raw manifest. The native loader stores this as 19.0.1.1.
LEGACY_WEB_MANIFEST='ece45d6a149396b0910db9d6076488d840f0eb8a83f1b27506e3f98a2b163fa1'
# ADR0089: one reviewed presentation-reader change, not general web backend access.
WEB_APPEARANCE_READER_PATH='addons/web/models/ir_http.py'
WEB_APPEARANCE_READER_BEFORE='717be34c311b75b9f7b9ab5fa547fc0ec9eacc6d9cb47edb1eaa903f4312292e'
WEB_APPEARANCE_READER_AFTER='7e01deba6fb7b6007b3ce34dd9984b156adbbe8d0940bc33ca6c5ff3479967ab'
# ADR0090: exact authenticated document metadata, not general QWeb/backend access.
WEB_BOOTSTRAP_VIEW_PATH='addons/web/views/webclient_templates.xml'
WEB_BOOTSTRAP_VIEW_BEFORE='075e913c055a049b1b4c4647dc4cac15b4ec500ac27c66d351372ab93a359458'
WEB_BOOTSTRAP_VIEW_AFTER='e60f16121067bfeb3dfbafe24d8ab54605573f5d46de240dbad5f6b3a8cb1eae'
# ADR0091: synchronize only the validated current-user presentation language.
WEB_LOCALE_READER_PATH=WEB_APPEARANCE_READER_PATH
WEB_LOCALE_READER_BEFORE=WEB_APPEARANCE_READER_AFTER
WEB_LOCALE_READER_AFTER='eada15def5a6756eab93e0e76f67cc0a3d88ae189c54b882c4429256cdf55f63'
# The shared filter validator keeps scoped searches at caller privilege.
WEB_DOMAIN_READER_PATH='addons/web/controllers/domain.py'
WEB_DOMAIN_READER_BEFORE='41d7e1368821ef8808d325553beadd507e6a3642f2ce3f9914771db79a907625'
WEB_DOMAIN_READER_AFTER='c3a2b5790671d03bddad071d0301c452df5f68d7747b1dfb95c8388c2d662616'


def _reviewed_icon_asset_relocation(before,after,files):
    """One exact shared-primitive move, not a configurable asset-graph escape."""
    group='web._assets_interface_icons'
    primitive=['web/static/src/interface/'+name for name in
        ('icons/lucide.js','icon.js','icon.xml','icon.scss')]
    if not isinstance(before,dict) or not isinstance(after,dict) or group in before:
        return False
    expected=copy.deepcopy(before)
    backend=expected.get('web.assets_backend')
    foundation='web/static/src/interface/foundation.css'
    if not isinstance(backend,list) or backend.count(foundation)!=1:
        return False
    index=backend.index(foundation)+1
    if backend[index:index+3]!=primitive[:3] or any(backend.count(path)!=1 for path in primitive[:3]):
        return False
    del backend[index:index+3]
    for bundle in ('web._assets_core','web.assets_frontend'):
        values=expected.get(bundle)
        owl='web/static/lib/owl/odoo_module.js'
        if not isinstance(values,list) or values.count(owl)!=1:
            return False
        values.insert(values.index(owl)+1,['include',group])
    expected[group]=primitive
    return expected==after and all(isinstance(files.get('addons/'+path),str)
        and re.fullmatch('[0-9a-f]{64}',files['addons/'+path]) for path in primitive)


def _reviewed_bootstrap_theme_assets(before, after, files):
    """Permit the fixed backend-only theme insertions in compilation order."""
    if not isinstance(before, dict) or not isinstance(after, dict):
        return False
    base_path = 'web/static/src/scss/'
    variables = base_path + 'meridian_bootstrap_variables.scss'
    utilities = base_path + 'meridian_bootstrap_utilities.scss'
    for path in (variables, utilities):
        digest = files.get('addons/' + path)
        if not isinstance(digest, str) or not re.fullmatch('[0-9a-f]{64}', digest):
            return False

    expected = copy.deepcopy(before)
    pre_variables = base_path + 'pre_variables.scss'
    for name in ('web.assets_backend', 'web.assets_backend_lazy'):
        bundle = expected.get(name)
        if not isinstance(bundle, list) or bundle.count(pre_variables) != 1 or variables in bundle:
            return False
        bundle.insert(bundle.index(pre_variables), variables)

    backend = expected['web.assets_backend']
    bootstrap = ['include', 'web._assets_bootstrap_backend']
    directive = ['after', base_path + 'utilities_custom_backend.scss', utilities]
    if backend.count(bootstrap) != 1 or directive in backend or utilities in backend:
        return False
    backend.insert(backend.index(bootstrap) + 1, directive)
    return expected == after


def require_web_presentation_manifest(previous,target,files):
    """Keep declarations and allow local appends or reviewed asset ordering.

    The exact manifest/file hashes still enter the staged runtime and approval.
    This permits publishing new reusable components, not arbitrary asset graph
    edits or data/dependency changes disguised as presentation maintenance.
    """
    if ({k:v for k,v in previous.items() if k not in ('version','assets')}
            !={k:v for k,v in target.items() if k not in ('version','assets')}
            or ('assets' in previous)!=('assets' in target)):
        raise OperatorError('Web presentation maintenance must preserve manifest declarations')
    before,after=previous.get('assets'),target.get('assets')
    if before==after:return
    if _reviewed_icon_asset_relocation(before,after,files):return
    if _reviewed_bootstrap_theme_assets(before,after,files):return
    message='Web maintenance permits only appended inventoried shared-interface asset references'
    if (not isinstance(before,dict) or not isinstance(after,dict) or before.keys()!=after.keys()
            or any(before[key]!=after[key] for key in before if key!='web.assets_backend')):
        raise OperatorError(message)
    old,new=before.get('web.assets_backend'),after.get('web.assets_backend')
    if not isinstance(old,list) or not isinstance(new,list) or len(new)<=len(old) or new[:len(old)]!=old:
        raise OperatorError(message)
    added=set()
    for asset in new[len(old):]:
        if (not isinstance(asset,str)
                or not re.fullmatch(r'web/static/src/interface/[A-Za-z0-9_./-]+\.(?:js|xml|css|scss)',asset)
                or any(part in ('','.','..') for part in asset.split('/'))
                or asset in old or asset in added):
            raise OperatorError(message)
        digest=files.get('addons/'+asset)
        if not isinstance(digest,str) or not re.fullmatch('[0-9a-f]{64}',digest):
            raise OperatorError(message)
        added.add(asset)


def core_python_changes(base, runtime):
    """Reviewed dependency maintenance; never install or execute build metadata.

    The complete target is subsequently solved against all artifact constraints.
    This guard additionally forbids interpreter changes, hidden downgrades and
    removals. PyPDF2 has one reviewed successor already supported by Odoo.
    """
    changed = (base['python_metadata'] != runtime['python_metadata'] or
               base['python_lock_digest'] != runtime['python_lock_digest'])
    if not changed:
        return None
    if any(not base.get(key) or base.get(key) != runtime.get(key) for key in ('python', 'architecture', 'markers')):
        raise OperatorError('Python maintenance must preserve interpreter, architecture and marker environment')
    if base['python_lock_digest'] == runtime['python_lock_digest']:
        raise OperatorError('Python distribution changes require a changed exact dependency lock')
    for image in (base, runtime):
        if not isinstance(image['python_lock_digest'], str) or not re.fullmatch(r'sha256:[0-9a-f]{64}', image['python_lock_digest']):
            raise OperatorError('Python maintenance requires exact dependency lock digests')

    def index(image):
        result = {}
        for item in image['python_metadata']:
            name, version = item.get('name'), item.get('version')
            if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?', name):
                raise OperatorError('Python maintenance requires valid distribution names')
            key = canonicalize_name(name)
            if key in result:
                raise OperatorError('Python maintenance rejects duplicate normalized distribution names')
            try:
                if not isinstance(version, str):
                    raise InvalidVersion(str(version))
                Version(version)
            except InvalidVersion as error:
                raise OperatorError('Python maintenance requires valid distribution versions') from error
            if (item.get('kind') != 'runtime_distribution' or not isinstance(item.get('digest'), str) or
                    not re.fullmatch(r'sha256:[0-9a-f]{64}', item['digest'])):
                raise OperatorError('Python maintenance requires independently observed runtime distribution digests')
            result[key] = item
        return result

    before, after = index(base), index(runtime)
    removed, added = before.keys() - after.keys(), after.keys() - before.keys()
    if removed and not (removed == {'pypdf2'} and 'pypdf' in added):
        raise OperatorError('Python maintenance cannot remove distributions except reviewed PyPDF2 to pypdf replacement')
    if any(Version(after[name]['version']) < Version(before[name]['version']) for name in before.keys() & after.keys()):
        raise OperatorError('Python maintenance cannot downgrade distributions')
    changes = [{'name': name, 'previous': copy.deepcopy(before.get(name)), 'target': copy.deepcopy(after.get(name))}
               for name in sorted(before.keys() | after.keys()) if before.get(name) != after.get(name)]
    if not changes:
        raise OperatorError('Python maintenance requires concrete distribution changes, not lock-only edits')
    versions = [image.get('platform_version', '') for image in (base, runtime)]
    if (any(not re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)', v) for v in versions)
            or Version(versions[1]) <= Version(versions[0])):
        raise OperatorError('Python maintenance requires a strictly versioned SDK/platform release')
    files = [image['inventory']['files'] for image in (base, runtime)]
    for path in ('packages/platform_sdk/modular_platform/projection.py', 'addons/mp_core/__manifest__.py'):
        if path not in files[0] or path not in files[1] or files[0][path] == files[1][path]:
            raise OperatorError('Python maintenance requires versioned core and SDK source changes')
    return {'previous_lock_digest': base['python_lock_digest'], 'target_lock_digest': runtime['python_lock_digest'],
            'distributions': changes}


def validate_core_upgrade(base,runtime,descriptor):
    """Versioned platform maintenance, deliberately distinct from static deploy."""
    if base is None or descriptor['base_image_id']==descriptor['target_image_id']:
        raise OperatorError('Core upgrade requires independently observed base and distinct image')
    before,after=base['inventory'],runtime['inventory']
    if (before.get('artifacts')!=after.get('artifacts') or before['native_addons']!=after['native_addons']
            or before['policy']!=after['policy']):
        raise OperatorError('Core upgrade must preserve package/native dependency policy')
    core_python_changes(base, runtime)
    manifests,new_manifests=base.get('native_manifests'),runtime.get('native_manifests')
    if not manifests or not new_manifests or manifests.keys()!=new_manifests.keys():
        raise OperatorError('Core upgrade requires independently read native manifests')
    old,new=before['files'],after['files']
    changed=sorted(name for name in old.keys()|new.keys() if old.get(name)!=new.get(name))
    packaged={item['addon'] for item in before.get('artifacts',{}).values()}
    allowed=(CORE_ADDONS & manifests.keys()) - packaged
    prefixes=('packages/platform_sdk/','packages/contracts/',
              *(f'addons/{name}/' for name in allowed if name!='web'))
    if 'web' in allowed:prefixes+=('addons/web/static/',)
    web_manifest='addons/web/__manifest__.py' if 'web' in allowed else None
    reviewed_appearance=('web' in allowed
        and old.get(WEB_APPEARANCE_READER_PATH)==WEB_APPEARANCE_READER_BEFORE
        and new.get(WEB_APPEARANCE_READER_PATH)==WEB_APPEARANCE_READER_AFTER)
    reviewed_bootstrap=('web' in allowed
        and old.get(WEB_BOOTSTRAP_VIEW_PATH)==WEB_BOOTSTRAP_VIEW_BEFORE
        and new.get(WEB_BOOTSTRAP_VIEW_PATH)==WEB_BOOTSTRAP_VIEW_AFTER)
    reviewed_locale=('web' in allowed
        and old.get(WEB_LOCALE_READER_PATH)==WEB_LOCALE_READER_BEFORE
        and new.get(WEB_LOCALE_READER_PATH)==WEB_LOCALE_READER_AFTER)
    reviewed_domain=('web' in allowed
        and old.get(WEB_DOMAIN_READER_PATH)==WEB_DOMAIN_READER_BEFORE
        and new.get(WEB_DOMAIN_READER_PATH)==WEB_DOMAIN_READER_AFTER)
    parser_changed=PARSER_PATH in changed
    if parser_changed and (not reviewed_transition(before,after) or 'mp_compat' not in allowed
            or 'addons/mp_compat/__manifest__.py' not in changed):
        raise OperatorError('Native numeric correction requires exact reviewed bytes/provenance and versioned compatibility maintenance')
    if not parser_changed and before.get('generated_patches',[])!=after.get('generated_patches',[]):
        raise OperatorError('Core upgrade cannot alter generated patch attestations')
    if any(not name.startswith(prefixes) and name!=web_manifest and not (parser_changed and name==PARSER_PATH)
           and not (reviewed_appearance and name==WEB_APPEARANCE_READER_PATH)
           and not (reviewed_locale and name==WEB_LOCALE_READER_PATH)
           and not (reviewed_domain and name==WEB_DOMAIN_READER_PATH)
           and not (reviewed_bootstrap and name==WEB_BOOTSTRAP_VIEW_PATH) for name in changed):
        raise OperatorError('Core upgrade includes packaged/upstream/unsupported native changes')
    touched={name for name in allowed if any(path.startswith(f'addons/{name}/') for path in changed)}
    if not touched or any(manifests[name]!=new_manifests[name] for name in manifests.keys()-touched):
        raise OperatorError('Core upgrade needs a concrete versioned core source change')
    upgrades=[]
    for name in sorted(touched):
        prior,version=manifests[name].get('version'),new_manifests[name].get('version')
        legacy_web=(name=='web' and prior=='1.1' and old.get(web_manifest)==LEGACY_WEB_MANIFEST)
        comparison_prior='19.0.1.1.0' if legacy_web else prior
        if name=='web':require_web_presentation_manifest(manifests[name],new_manifests[name],new)
        if (not isinstance(comparison_prior,str) or not isinstance(version,str) or not re.fullmatch(CORE_VERSION,comparison_prior)
                or not re.fullmatch(CORE_VERSION,version) or Version(version)<=Version(comparison_prior)
                or f'addons/{name}/__manifest__.py' not in changed):
            raise OperatorError('Every changed core addon requires a strictly increasing canonical native version')
        migrations=[]
        for path in sorted(old.keys()|new.keys()):
            prefix=f'addons/{name}/migrations/'
            if not path.startswith(prefix):continue
            directory=path[len(prefix):].split('/')[0]
            if not re.fullmatch(CORE_VERSION,directory):
                raise OperatorError('Core migration requires a canonical native version directory')
            if Version(directory)<=Version(comparison_prior) and old.get(path)!=new.get(path):
                raise OperatorError('Core upgrade cannot rewrite previously applicable migrations')
            if Version(comparison_prior)<Version(directory)<=Version(version) and path in new:
                migrations.append({'path':path,'sha256':new[path]})
        upgrades.append({'addon':name,'previous_version':prior,'target_version':version,'migrations':migrations})
    return ([{'path':name,'previous_sha256':old.get(name),'target_sha256':new.get(name)} for name in changed],upgrades)


def validate_plugin_core_stability(base,runtime):
    if base is None:raise OperatorError('Native plugin plan requires independently observed base runtime')
    packaged={item['addon'] for image in (base,runtime) for item in image['inventory'].get('artifacts',{}).values()}
    prefixes=('artifacts/','packages/platform_sdk/','packages/contracts/',*(f'addons/{name}/' for name in packaged))
    old,new=base['inventory']['files'],runtime['inventory']['files']
    if any(old.get(path)!=new.get(path) and not path.startswith(prefixes) for path in old.keys()|new.keys()):
        raise OperatorError('Plugin operation cannot carry native core/upstream changes; use explicit core maintenance')


def prepare_staged_plan(document,sites,catalog,runtime,descriptor,*,targets,operation_type,operation_id,created_at,base_runtime=None,feature_states=()):
    if runtime.get('published_release_protocol')!=1:
        raise OperatorError('Staged native operations require an image with the published-release profile reader')
    if operation_type=='remove':
        if feature_states:raise OperatorError('Source removal cannot change feature availability')
        from .artifact_removal import prepare_staged_removal
        return prepare_staged_removal(document,sites,catalog,runtime,descriptor,targets=targets,
            operation_id=operation_id,created_at=created_at,base_runtime=base_runtime)
    if operation_type not in ('install','upgrade','deploy','core_upgrade'):
        raise OperatorError('Staged native planning requires install, upgrade, platform deploy or core upgrade')
    if operation_type in ('install','upgrade'):validate_plugin_core_stability(base_runtime,runtime)
    platform_diff=validate_platform_deploy(base_runtime,runtime,descriptor) if operation_type=='deploy' else None
    core_changes=None
    if operation_type=='core_upgrade':
        platform_diff,core_changes=validate_core_upgrade(base_runtime,runtime,descriptor)
        for site in sites:
            native={item['addon']:item for item in site['native_modules']}
            if any(change['addon'] not in native or native[change['addon']]['state']!='installed'
                    or native[change['addon']]['version']!=(
                        '19.0.1.1' if change['addon']=='web' and change['previous_version']=='1.1'
                        else change['previous_version']) for change in core_changes):
                raise OperatorError('Core upgrade base database versions must match independently observed source')
    external=[p for p in document['state']['release_lock']['plugins'] if p['runtime']=='external_service']
    selected,environment,provenance=runtime_inputs(runtime,catalog,external_plugins=external)
    by_plugin={item['manifest']['plugin']['id']:item for item in selected}
    by_site={site['site_id']:site for site in sites}
    reinstall=operation_type=='install' and any(i['metadata_state']=='removed' and any(
        t['site_id']==site['site_id'] and t['plugin_id']==i['plugin_id'] for t in targets) for site in sites for i in site['installations'])
    reinstall_spec=None
    if reinstall:
        if any(t['action']!='install' for t in targets):raise OperatorError('Reinstall requires initial-install targets; upgrade existing changed dependencies separately first')
        activation=install_activation_targets({'operation_lock':{'targets':targets,'feature_states':list(feature_states)}}) if feature_states else targets
        ids={i['installation_id']:i['plugin_id'] for i in document['state']['installations']}
        choices={(ids[b['consumer_installation_id']],b['alias'],b['site_id'],b['workspace_id']):b['provider_plugin_id'] for b in document['state'].get('bindings',[])}
        solution=resolve_release(selected,runtime['python_metadata'],environment,
            {p['plugin_id']:'=='+p['version'] for p in selected},scoped_provider_choices=choices,
            core_python=[p['name']+'=='+p['version'] for p in runtime['python_metadata']])
        entries={p['plugin_id']:dict(runtime=p['manifest']['runtime']['kind'],native_addon=p['manifest']['runtime'].get('addon_name'),
                 plugin_id=p['plugin_id'],activation=p['manifest']['activation'],
                 provided_apis=[dict(service_id=s['id'],api_version=s['api_version']) for s in p['manifest']['services']['provides']],
                 hard_dependencies=p['manifest']['dependencies']['plugins'],permissions=p['manifest']['permissions']) for p in selected}
        reinstall_spec=install_scope_spec(document,sites,activation_targets=activation,entries=entries,service_selection=solution['bindings'])
        targets=reinstall_spec['targets'];feature_states=reinstall_spec['feature_states']
    elif feature_states:
        raise OperatorError('Post-feature states require a validated retained-scope reinstall')
    feature_map={(r['installation_id'],r['workspace_id']):r['availability'] for r in feature_states}
    for target in targets:
        site=by_site.get(target['site_id'])
        site_native=target['workspace_id'] is None
        if site_native:
            if target['plugin_id'] not in by_plugin:raise OperatorError('Site-native target lacks its verified package')
            require_site_manifest(by_plugin[target['plugin_id']]['manifest'])
            if site is None or not isinstance(site.get('native_modules'),list):
                raise OperatorError('Site-native staging requires observed native registry state')
            if target['action']=='install' and not any(i['plugin_id']==target['plugin_id'] for i in site['installations']) and any(
                    m['addon']==by_plugin[target['plugin_id']]['manifest']['runtime']['addon_name'] for m in site['native_modules']):
                raise OperatorError('Installed unregistered native addon requires an explicit adoption transition')
        if (site is None or not site_native and not any(item['workspace_id']==target['workspace_id'] and (item['state']=='active' or feature_map.get((target['installation_id'],target['workspace_id']))=='suspended') for item in site['workspaces'])
                or target['plugin_id'] not in by_plugin or target['action'] not in (('deploy',) if operation_type in ('deploy','core_upgrade') else ('install','upgrade'))
                or by_plugin[target['plugin_id']]['manifest']['runtime']['kind']!='native'
                or target['installation_id']!=installation_id(site,target['plugin_id'])):
            raise OperatorError('Staged target differs from current site/workspace/installation identity')
    current=document['state']['release_lock']
    old={item['plugin_id']:item for item in current['plugins']}
    requested={plugin:'=='+item['manifest']['plugin']['version'] for plugin,item in by_plugin.items()}
    update=[plugin for plugin,item in by_plugin.items() if plugin not in old or old[plugin]['digest']!=item['digest']]
    old_python={canonicalize_name(item['name']):item for item in current['python_solution']}
    update.extend('python:'+canonicalize_name(item['name']) for item in runtime['python_metadata']
        if canonicalize_name(item['name']) not in old_python or old_python[canonicalize_name(item['name'])]['digest']!=item['digest'])
    target_document=copy.deepcopy(document)
    target_document.update(environment=environment,provenance=provenance,python_metadata=runtime['python_metadata'])
    target_document['request']={'operation_type':operation_type,'requested':requested,'targets':copy.deepcopy(targets),
        'update':update,'core_python':[item['name']+'=='+item['version'] for item in runtime['python_metadata']],
        'operation_id':operation_id,'created_at':created_at}
    grants={(site['site_id'],item['workspace_id'],item['installation_id'],item['capability']):item for site in sites for item in site.get('grants',[])}
    changes=[]
    for target in targets:
        prior={item['capability'] for item in old.get(target['plugin_id'],{}).get('permissions',{}).get('requests',[])}
        for requested_capability in by_plugin[target['plugin_id']]['manifest']['permissions']['requests']:
            capability=requested_capability['capability']
            existing=grants.get((target['site_id'],target['workspace_id'],target['installation_id'],capability))
            if (not existing and target['action']=='install') or target['action']=='upgrade' and capability not in prior:
                changes.append({'plugin_id':target['plugin_id'],'workspace_id':target['workspace_id'],'capability':capability,'action':'grant'})
    target_document['request']['permission_changes']=changes
    if reinstall_spec is not None:
        target_document['request']['permission_changes']=reinstall_spec['permission_changes']
        target_document['request']['feature_states']=list(feature_states)
    retained=[name for name,item in by_plugin.items() if name in old and old[name]['digest']==item['digest']]
    bundle=prepare_document(target_document,catalog,retained_trust_for=retained)
    if operation_type in ('deploy','core_upgrade'):
        if (bundle['operation_lock']['bindings']!=document['state'].get('bindings',[])
                or bundle['operation_lock']['endpoints']!=document['state'].get('endpoints',[]) or bundle['plan']['permission_changes']):
            raise OperatorError('Platform deploy must preserve bindings/endpoints/grants')
        bundle['operation_lock']['platform_source_diff']=platform_diff
        if core_changes is not None:bundle['operation_lock']['native_core_changes']=core_changes
        if operation_type=='core_upgrade':
            python_changes=core_python_changes(base_runtime,runtime)
            if python_changes is not None:bundle['operation_lock']['python_dependency_changes']=python_changes
    for target in targets:
        required=set(by_plugin[target['plugin_id']]['manifest']['dependencies']['plugins'])
        required.update(item['provider'] for item in bundle['operation_lock']['release']['service_selection']
            if item['consumer']==target['plugin_id'] and not item['optional']
            and binding_matches_scope(item,target['site_id'],target['workspace_id']))
        previous=next((item for item in document['state']['installations'] if item['installation_id']==target['installation_id']
            and item['workspace_id']==target['workspace_id']),None)
        needs_enabled=target['action']=='install' or previous and previous['feature_state']=='enabled'
        for plugin in required:
            planned=next((item for item in targets if item['plugin_id']==plugin and item['site_id']==target['site_id']
                and item['workspace_id']==target['workspace_id']),None)
            existing=next((item for item in document['state']['installations'] if item['plugin_id']==plugin
                and item['site_id']==target['site_id'] and item['workspace_id']==target['workspace_id']),None)
            if planned and planned['action']=='install':continue
            if not existing or existing['state']!='installed' or existing['metadata_state']!='installed' or needs_enabled and existing['feature_state']!='enabled':
                raise OperatorError('Staged activation omits an installed/enabled required workspace dependency')
    actual={item['plugin_id']:item['digest'] for item in bundle['operation_lock']['release']['plugins']}
    expected={plugin:item['digest'] for plugin,item in by_plugin.items()}
    if actual!=expected or descriptor['inventory_digest']!=runtime['inventory_digest'] or descriptor['runtime_digest']!=data_digest(runtime):
        raise OperatorError('Solved release differs from the independently staged executable image')
    bundle['operation_lock']['staged_image']=copy.deepcopy(descriptor)
    bundle['operation_lock']['known_unknowns'].append('The staged image includes fully trusted native core/runtime code; image rollback alone does not restore database state.')
    bundle['plan']['dependency_lock_digest']=data_digest(bundle['operation_lock'])
    bundle['plan_hash']=plan_hash(bundle['plan'])
    bundle['display']=_display(bundle['plan'],bundle['operation_lock'])
    check_bundle(bundle,document['state'])
    return bundle


class StageStore:
    def __init__(self,store,configuration,catalog):
        self.store,self.configuration,self.catalog=store,configuration,catalog
        self.root=store.root/'releases'/configuration['deployment_id']

    def stage(self,image_id):
        config=self.configuration
        with OperationLocks(self.store.root/'locks',config['deployment_id'],[site['site_id'] for site in config['sites']]):
            self.store._authorize_plan({'deployment_id':config['deployment_id'],'site_ids':[site['site_id'] for site in config['sites']],
                'policy_version':config['policy_version'],'operator_authorization_generation':config['operator_authorization_generation']})
            DockerObserver(config).read() # Verify the selected current target before stage enrollment.
            runtime=inspect_image(image_id);snapshot=self.catalog.snapshot()
            runtime_inputs(runtime,snapshot) # All packaged artifact identities/trust must exist.
            record={'schema_version':1,'base_configuration':config,'image_id':image_id,'runtime':runtime,
                'staged_at':datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
            descriptor={'stage_digest':data_digest(record),'base_image_id':config['image_id'],'target_image_id':image_id,
                'inventory_digest':runtime['inventory_digest'],'runtime_digest':data_digest(runtime)}
            protect_directory(self.root)
            path=self.root/(descriptor['stage_digest'][7:]+'.json')
            if path.exists():
                self.store._regular(path)
                if load_json(path.read_bytes())!=record:raise OperatorError('Immutable staged release conflict')
            else:_write_new(path,record)
            temporary=self.root/('active-'+descriptor['stage_digest'][7:]+'.tmp')
            _write_new(temporary,descriptor)
            os.replace(temporary,self.root/'active.json')
            return descriptor

    def load(self,descriptor=None,*,recheck=True):
        verify_private_directory(self.root)
        active=self.root/'active.json';self.store._regular(active)
        selected=load_json(active.read_bytes())
        if descriptor is not None and descriptor!=selected:
            raise OperatorError('Independently selected staged release changed; prepare/review again')
        descriptor=selected
        if (set(descriptor)!={'stage_digest','base_image_id','target_image_id','inventory_digest','runtime_digest'}
                or any(not isinstance(value,str) or not re.fullmatch('sha256:[0-9a-f]{64}',value) for value in descriptor.values())):
            raise OperatorError('Exact immutable staged image descriptor required')
        path=self.root/(descriptor['stage_digest'][7:]+'.json');self.store._regular(path);record=load_json(path.read_bytes())
        if 'foundation_transition' in record:
            raise OperatorError('Historical foundation transitions are retired; use the exact sealed 46/47/49 kit source/tooling')
        if (data_digest(record)!=descriptor['stage_digest'] or record['base_configuration']!=self.configuration
                or record['image_id']!=descriptor['target_image_id'] or self.configuration['image_id']!=descriptor['base_image_id']
                or data_digest(record['runtime'])!=descriptor['runtime_digest'] or record['runtime']['inventory_digest']!=descriptor['inventory_digest']):
            raise OperatorError('Staged image/configuration preimage mismatch or stale deployment')
        if recheck and inspect_image(record['image_id'])!=record['runtime']:
            raise OperatorError('Staged image runtime metadata changed since independent observation')
        runtime_inputs(record['runtime'],self.catalog.snapshot())
        return copy.deepcopy(descriptor),copy.deepcopy(record)
