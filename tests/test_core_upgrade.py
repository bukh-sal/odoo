"""Explicit core maintenance cannot masquerade as a static or plugin update."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'packages/platform_sdk'));sys.path.insert(0,str(ROOT/'tests'))
from modular_platform.contracts import ContractError,validate,plan_hash
from modular_platform.native_executor import native_maintenance_flags
from modular_platform.operator_os import OperatorError
from modular_platform.operator_store import OperatorStore
from modular_platform.plans import check_bundle,data_digest,_display
from modular_platform.release_staging import prepare_staged_plan,validate_core_upgrade,validate_platform_deploy,validate_plugin_core_stability
import test_platform_deploy as deploy
import test_release_staging as staged
from test_plans import ident,STAMP


class CoreUpgrade(unittest.TestCase):
    pin=deploy.PlatformDeploy.pin

    def setUp(self):
        deploy.PlatformDeploy.setUp(self)
        for runtime in [self.base,self.runtime]:
            for manifest in runtime['native_manifests'].values():manifest['version']='19.0.0.1.1'
            runtime['inventory']['files']['addons/mp_shell/__manifest__.py']='a'*64
        self.runtime['native_manifests']['mp_shell']['version']='19.0.0.1.2'
        self.runtime['inventory']['files']['addons/mp_shell/__manifest__.py']='b'*64
        self.runtime['inventory']['files']['addons/mp_shell/controllers.py']='c'*64
        self.site['native_modules']=[{'addon':name,'state':'installed','version':manifest['version']}
            for name,manifest in self.base['native_manifests'].items()]

    def prepare(self,targets=None):
        self.pin()
        return prepare_staged_plan(self.document,[self.site],self.catalog,self.runtime,self.descriptor,
            targets=[self.target] if targets is None else targets,operation_type='core_upgrade',
            operation_id=ident(500),created_at=STAMP,base_runtime=self.base)

    def test_exact_core_versions_sources_and_destructive_approval(self):
        bundle=self.prepare();validate('plan',bundle['plan']);check_bundle(bundle,self.document['state'])
        self.assertEqual(bundle['display']['native_core_changes'],[{'addon':'mp_shell','previous_version':'19.0.0.1.1',
            'target_version':'19.0.0.1.2','migrations':[]}])
        self.assertTrue(bundle['plan']['backup']['required']);self.assertTrue(bundle['plan']['destructive'])
        self.assertEqual(native_maintenance_flags(bundle,{}),['-u','mp_shell'])
        for destructive,trust in [(False,False),(True,False),(False,True)]:
            with self.subTest(destructive=destructive,trust=trust),self.assertRaises(OperatorError):
                OperatorStore._check_acks(bundle,{'destructive':destructive,'trust_expansion':trust,'permission_expansion':False})
        OperatorStore._check_acks(bundle,{'destructive':True,'trust_expansion':True,'permission_expansion':False})

    def test_plugin_free_core_has_real_site_scope_checkpoint_and_restart(self):
        self.document['state']['installations']=[]
        self.site['installations']=[]
        bundle=self.prepare(targets=[])
        self.assertEqual(bundle['operation_lock']['targets'],[])
        self.assertEqual(bundle['plan']['artifacts'],[])
        self.assertEqual(bundle['plan']['site_ids'],[self.site['site_id']])
        self.assertEqual(bundle['display']['maintenance_site_ids'],bundle['plan']['site_ids'])
        self.assertTrue(bundle['display']['native_code_requires_trust'])
        self.assertTrue(bundle['display']['restart_required'])
        self.assertTrue(bundle['plan']['backup']['required'])
        self.assertTrue(bundle['plan']['destructive'])
        check_bundle(bundle,self.document['state'])
        self.assertEqual(native_maintenance_flags(bundle,{}),['-u','mp_shell'])

    def test_empty_plugin_targets_cannot_omit_existing_native_scopes(self):
        with self.assertRaises(ValueError):self.prepare(targets=[])

    def test_independent_reconstruction_rejects_rehashed_core_version_forgery(self):
        bundle=self.prepare();validator=staged.StagedPlans.validator(self)
        validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle),self.document['state'])
        forged=copy.deepcopy(bundle);forged['operation_lock']['native_core_changes'][0]['target_version']='19.0.99.0.0'
        forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock']);forged['plan_hash']=plan_hash(forged['plan'])
        forged['display']=_display(forged['plan'],forged['operation_lock'])
        with self.assertRaisesRegex(OperatorError,'reconstruction'):validator(forged)

    def test_unversioned_downgrade_noncanonical_and_upstream_changes_deny(self):
        for case in ['same','downgrade','noncanonical','upstream','unlisted','manifest_hash']:
            runtime=copy.deepcopy(self.runtime)
            if case in ['same','downgrade','noncanonical']:
                runtime['native_manifests']['mp_shell']['version']={'same':'19.0.0.1.1','downgrade':'19.0.0.1.0','noncanonical':'19.0.00.1.2'}[case]
            elif case=='manifest_hash':runtime['inventory']['files']['addons/mp_shell/__manifest__.py']='a'*64
            else:runtime['inventory']['files']['odoo/http.py' if case=='upstream' else 'addons/mp_other/controllers.py']='d'*64
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(self.base,runtime,self.descriptor)
        with self.assertRaises(OperatorError):validate_core_upgrade(None,self.runtime,self.descriptor)
        with self.assertRaises(OperatorError):validate_core_upgrade(self.base,self.runtime,self.descriptor|{'target_image_id':self.descriptor['base_image_id']})

    def test_package_python_dependency_and_policy_changes_deny(self):
        for case in ['artifact','python','lock','dependency','policy']:
            runtime=copy.deepcopy(self.runtime)
            if case=='artifact':next(iter(runtime['inventory']['artifacts'].values()))['digest']='sha256:'+'d'*64
            elif case=='python':runtime['python_metadata']=[{'name':'unexpected'}]
            elif case=='lock':runtime['python_lock_digest']='sha256:'+'d'*64
            elif case=='dependency':runtime['inventory']['native_addons']['mp_shell']={'depends':['unknown']}
            else:runtime['inventory']['policy']['profile']='unreviewed'
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(self.base,runtime,self.descriptor)

    def test_migration_digests_and_historical_script_immutability(self):
        current='addons/mp_shell/migrations/19.0.0.1.2/post-release.py'
        self.runtime['inventory']['files'][current]='d'*64
        self.assertEqual(self.prepare()['display']['native_core_changes'][0]['migrations'],[{'path':current,'sha256':'d'*64}])
        old='addons/mp_shell/migrations/19.0.0.1.1/post-release.py'
        self.base['inventory']['files'][old]='e'*64;self.runtime['inventory']['files'][old]='e'*64
        self.prepare()
        for digest in ['f'*64,None]:
            if digest is None:self.runtime['inventory']['files'].pop(old)
            else:self.runtime['inventory']['files'][old]=digest
            with self.assertRaisesRegex(OperatorError,'previously applicable'):self.prepare()

    def test_database_versions_pending_native_state_and_omitted_scope_deny(self):
        native=next(row for row in self.site['native_modules'] if row['addon']=='mp_shell')
        for patch in [{'version':'19.0.0.0.1'},{'state':'to upgrade'}]:
            prior=copy.deepcopy(native);native.update(patch)
            with self.assertRaisesRegex(OperatorError,'base database versions'):self.prepare()
            native.clear();native.update(prior)
        second=self.document['state']['installations'][0]|{'workspace_id':ident(31)}
        self.document['state']['installations'].append(second)
        with self.assertRaisesRegex(ContractError,'every installed'):self.prepare()

    def test_static_deploy_and_plugin_operations_cannot_invoke_core_maintenance(self):
        with self.assertRaises(OperatorError):validate_platform_deploy(self.base,self.runtime,self.descriptor)
        with self.assertRaisesRegex(OperatorError,'Plugin operation cannot carry'):validate_plugin_core_stability(self.base,self.runtime)
        bundle=self.prepare()
        for operation in ['deploy','upgrade']:
            forged=copy.deepcopy(bundle);forged['plan']['operation_type']=operation
            with self.assertRaises(OperatorError):native_maintenance_flags(forged,{})
        bundle['operation_lock']['targets'][0]['action']='upgrade'
        with self.assertRaises(OperatorError):native_maintenance_flags(bundle,{'org.test.a':self.old})

    def test_app_requests_reject_core_operation_but_status_can_show_it(self):
        examples=ROOT/'packages/contracts/examples/v1'
        request=json.loads((examples/'operations-request.json').read_text());request['operation_type']='core_upgrade'
        with self.assertRaises(ContractError):validate('operations-request',request)
        view=json.loads((examples/'operations-view.json').read_text())
        view['plan']=json.loads((examples/'plan-core-upgrade.json').read_text())
        for row in view['targets']:row['action']='deploy'
        validate('operations-view',view)

    def web_transition(self, legacy=False):
        from modular_platform.release_staging import LEGACY_WEB_MANIFEST
        for runtime in (self.base,self.runtime):
            runtime['inventory']['native_addons']['web']={'depends':['base']}
            runtime['native_manifests']['web']={'version':'1.1' if legacy else '19.0.2.9.0','depends':['base']}
            runtime['inventory']['files']['addons/web/__manifest__.py']=LEGACY_WEB_MANIFEST if legacy else 'e'*64
            runtime['inventory']['files']['addons/web/static/src/webclient/shell/shell.xml']='a'*64
        self.runtime['native_manifests']['web']['version']='19.0.2.10.0'
        self.runtime['inventory']['files']['addons/web/__manifest__.py']='f'*64
        self.runtime['inventory']['files']['addons/web/static/src/webclient/shell/shell.xml']='b'*64
        self.site['native_modules'].append({'addon':'web','state':'installed','version':'19.0.1.1' if legacy else '19.0.2.9.0'})

    def test_web_presentation_upgrade_has_native_flags_and_independent_reconstruction(self):
        for legacy in (False,True):
            with self.subTest(legacy=legacy):
                self.setUp();self.web_transition(legacy)
                bundle=self.prepare()
                web=next(row for row in bundle['operation_lock']['native_core_changes'] if row['addon']=='web')
                self.assertEqual(web,{'addon':'web','previous_version':'1.1' if legacy else '19.0.2.9.0',
                                     'target_version':'19.0.2.10.0','migrations':[]})
                self.assertEqual(native_maintenance_flags(bundle,{}),['-u','mp_shell,web'])
                validator=staged.StagedPlans.validator(self)
                validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
                self.assertEqual(validator(bundle),self.document['state'])
                forged=copy.deepcopy(bundle)
                next(row for row in forged['operation_lock']['native_core_changes'] if row['addon']=='web')['target_version']='19.0.2.11.0'
                forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock'])
                forged['plan_hash']=plan_hash(forged['plan']);forged['display']=_display(forged['plan'],forged['operation_lock'])
                with self.assertRaises(OperatorError):validator(forged)

    def test_web_maintenance_rejects_backend_declaration_and_version_drift(self):
        self.web_transition()
        for case in ('backend','engine','declaration','same','downgrade','noncanonical'):
            runtime=copy.deepcopy(self.runtime)
            if case=='backend':runtime['inventory']['files']['addons/web/controllers/home.py']='d'*64
            elif case=='engine':runtime['inventory']['files']['odoo/http.py']='d'*64
            elif case=='declaration':runtime['native_manifests']['web']['depends']=['base','unknown']
            else:runtime['native_manifests']['web']['version']={'same':'19.0.2.9.0','downgrade':'19.0.2.8.0','noncanonical':'19.0.02.10.0'}[case]
            with self.subTest(case=case),self.assertRaises(OperatorError):
                validate_core_upgrade(self.base,runtime,self.descriptor)

    def test_unknown_legacy_web_and_unversioned_source_change_refuse(self):
        self.web_transition(legacy=True)
        for case in ('legacy_hash','legacy_version','missing_target_hash','legacy_downgrade'):
            base=copy.deepcopy(self.base);runtime=copy.deepcopy(self.runtime)
            if case=='legacy_hash':base['inventory']['files']['addons/web/__manifest__.py']='0'*64
            elif case=='legacy_version':base['native_manifests']['web']['version']='1.2'
            elif case=='missing_target_hash':
                runtime['inventory']['files']['addons/web/__manifest__.py']=base['inventory']['files']['addons/web/__manifest__.py']
            else:runtime['native_manifests']['web']['version']='19.0.0.99.0'
            with self.subTest(case=case),self.assertRaises(OperatorError):
                validate_core_upgrade(base,runtime,self.descriptor)

    def test_legacy_database_version_still_must_match_the_native_loader(self):
        self.web_transition(legacy=True)
        for state,version in [('installed','1.1'),('installed','19.0.1.2'),('uninstalled','19.0.1.1')]:
            native=next(row for row in self.site['native_modules'] if row['addon']=='web')
            native.update(state=state,version=version)
            with self.subTest(state=state,version=version),self.assertRaisesRegex(OperatorError,'base database versions'):
                self.prepare()

    def shared_web_assets(self,asset='web/static/src/interface/page_header.js'):
        self.web_transition()
        existing=['web/static/src/interface/foundation.css','web/static/src/interface/query_disclosure.js']
        for runtime in (self.base,self.runtime):
            runtime['native_manifests']['web']['assets']={'web.assets_backend':list(existing),'web.other':['unchanged.js']}
        self.runtime['native_manifests']['web']['assets']['web.assets_backend'].append(asset)
        self.runtime['inventory']['files']['addons/'+asset]='9'*64
        return existing,asset

    def test_shared_interface_asset_addition_has_real_independent_reconstruction(self):
        _,asset=self.shared_web_assets();bundle=self.prepare()
        row=next(r for r in bundle['operation_lock']['platform_source_diff'] if r['path']=='addons/'+asset)
        self.assertEqual(row,{'path':'addons/'+asset,'previous_sha256':None,'target_sha256':'9'*64})
        validator=staged.StagedPlans.validator(self)
        validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle),self.document['state'])
        forged=copy.deepcopy(bundle)
        next(r for r in forged['operation_lock']['platform_source_diff'] if r['path']=='addons/'+asset)['target_sha256']='8'*64
        forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock'])
        forged['plan_hash']=plan_hash(forged['plan']);forged['display']=_display(forged['plan'],forged['operation_lock'])
        with self.assertRaisesRegex(OperatorError,'reconstruction'):validator(forged)

    def test_shared_asset_refs_cannot_change_other_manifest_or_bundle_declarations(self):
        existing,asset=self.shared_web_assets()
        for case in ('remove','reorder','duplicate','directive','other_bundle','new_bundle','data','depends','missing','bad_hash'):
            runtime=copy.deepcopy(self.runtime);manifest=runtime['native_manifests']['web'];assets=manifest['assets']
            if case=='remove':assets['web.assets_backend']=existing[1:]+[asset]
            elif case=='reorder':assets['web.assets_backend']=list(reversed(existing))+[asset]
            elif case=='duplicate':assets['web.assets_backend'].append(asset)
            elif case=='directive':assets['web.assets_backend'].append(['include','foreign.bundle'])
            elif case=='other_bundle':assets['web.other'].append(asset)
            elif case=='new_bundle':assets['web.new']=[asset]
            elif case=='data':manifest['data']=['views/new_authority.xml']
            elif case=='depends':manifest['depends'].append('unknown')
            elif case=='missing':runtime['inventory']['files'].pop('addons/'+asset)
            else:runtime['inventory']['files']['addons/'+asset]='not-a-file-hash'
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(self.base,runtime,self.descriptor)

    def test_asset_refs_stay_literal_canonical_local_shared_ui_files(self):
        existing,_=self.shared_web_assets()
        for asset in ('https://example.test/code.js','web/static/src/interface/../core/code.js',
                      'web/static/src/interface//code.js','web/static/src/interface/**/*',
                      'web/static/src/core/code.js','other/static/src/code.js',
                      'web/static/src/interface/run.py','web/static/src/interface/code.js?x=1'):
            runtime=copy.deepcopy(self.runtime)
            runtime['native_manifests']['web']['assets']['web.assets_backend']=existing+[asset]
            runtime['inventory']['files']['addons/'+asset]='9'*64
            with self.subTest(asset=asset),self.assertRaises(OperatorError):validate_core_upgrade(self.base,runtime,self.descriptor)

    def test_local_shared_asset_formats_and_nested_versioned_names_are_supported(self):
        for name in ('headers/page-header.v1.js','headers/page_header.xml','styles/controls.css','styles/controls.scss'):
            with self.subTest(name=name):
                self.setUp();self.shared_web_assets('web/static/src/interface/'+name)
                self.prepare()

    def test_bootstrap_theme_only_admits_the_inventoried_backend_insertions(self):
        self.web_transition()
        scss = 'web/static/src/scss/'
        variables = scss + 'meridian_bootstrap_variables.scss'
        utilities = scss + 'meridian_bootstrap_utilities.scss'
        pre_variables = scss + 'pre_variables.scss'
        bootstrap = ['include', 'web._assets_bootstrap_backend']
        directive = ['after', scss + 'utilities_custom_backend.scss', utilities]
        self.base['native_manifests']['web']['assets'] = {
            'web.assets_backend': [pre_variables, bootstrap],
            'web.assets_backend_lazy': [pre_variables],
            'web.assets_frontend': [pre_variables],
        }
        self.runtime['native_manifests']['web']['assets'] = {
            'web.assets_backend': [variables, pre_variables, bootstrap, directive],
            'web.assets_backend_lazy': [variables, pre_variables],
            'web.assets_frontend': [pre_variables],
        }
        for asset in (variables, utilities):
            self.runtime['inventory']['files']['addons/' + asset] = '9' * 64

        bundle = self.prepare()
        validator = staged.StagedPlans.validator(self)
        validator.observer.read = lambda: {'sites': [copy.deepcopy(self.site)], 'runtime': copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle), self.document['state'])

        for case in ('wrong_order', 'other_bundle', 'duplicate', 'anchor', 'missing_file', 'invalid_digest'):
            runtime = copy.deepcopy(self.runtime)
            assets = runtime['native_manifests']['web']['assets']
            files = runtime['inventory']['files']
            if case == 'wrong_order':
                assets['web.assets_backend_lazy'].reverse()
            elif case == 'other_bundle':
                assets['web.assets_frontend'].insert(0, variables)
            elif case == 'duplicate':
                assets['web.assets_backend'].append(variables)
            elif case == 'anchor':
                assets['web.assets_backend'][-1][1] = pre_variables
            elif case == 'missing_file':
                files.pop('addons/' + variables)
            else:
                files['addons/' + utilities] = 'not-a-digest'
            with self.subTest(case=case), self.assertRaises(OperatorError):
                validate_core_upgrade(self.base, runtime, self.descriptor)


    def appearance_reader_transition(self):
        self.web_transition()
        path='addons/web/models/ir_http.py'
        self.base['inventory']['files'][path]='717be34c311b75b9f7b9ab5fa547fc0ec9eacc6d9cb47edb1eaa903f4312292e'
        self.runtime['inventory']['files'][path]='7e01deba6fb7b6007b3ce34dd9984b156adbbe8d0940bc33ca6c5ff3479967ab'
        return path

    def test_exact_reviewed_appearance_reader_has_independent_reconstruction(self):
        path=self.appearance_reader_transition()
        bundle=self.prepare()
        reader=next(row for row in bundle['operation_lock']['platform_source_diff'] if row['path']==path)
        self.assertEqual(reader['previous_sha256'],self.base['inventory']['files'][path])
        self.assertEqual(reader['target_sha256'],self.runtime['inventory']['files'][path])
        validator=staged.StagedPlans.validator(self)
        validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle),self.document['state'])
        forged=copy.deepcopy(bundle)
        next(row for row in forged['operation_lock']['platform_source_diff'] if row['path']==path)['target_sha256']='8'*64
        forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock'])
        forged['plan_hash']=plan_hash(forged['plan']);forged['display']=_display(forged['plan'],forged['operation_lock'])
        with self.assertRaisesRegex(OperatorError,'reconstruction'):validator(forged)

    def test_appearance_reader_does_not_authorize_unknown_or_other_backend_changes(self):
        path=self.appearance_reader_transition()
        for case in ('unknown_before','unknown_after','missing_before','missing_after','other_backend'):
            base=copy.deepcopy(self.base);runtime=copy.deepcopy(self.runtime)
            if case=='unknown_before':base['inventory']['files'][path]='0'*64
            elif case=='unknown_after':runtime['inventory']['files'][path]='0'*64
            elif case=='missing_before':base['inventory']['files'].pop(path)
            elif case=='missing_after':runtime['inventory']['files'].pop(path)
            else:runtime['inventory']['files']['addons/web/controllers/home.py']='0'*64
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(base,runtime,self.descriptor)

    def test_appearance_reader_still_requires_versioned_core_maintenance(self):
        self.appearance_reader_transition()
        with self.assertRaises(OperatorError):validate_platform_deploy(self.base,self.runtime,self.descriptor)
        with self.assertRaises(OperatorError):validate_plugin_core_stability(self.base,self.runtime)
        self.runtime['native_manifests']['web']['version']=self.base['native_manifests']['web']['version']
        with self.assertRaises(OperatorError):validate_core_upgrade(self.base,self.runtime,self.descriptor)

    def test_reviewed_appearance_reader_hashes_bind_only_the_current_presentation_method(self):
        import hashlib
        from modular_platform.release_staging import WEB_APPEARANCE_READER_PATH,WEB_APPEARANCE_READER_BEFORE,WEB_APPEARANCE_READER_AFTER
        from test_web_locale_rendering import before_locale_fix
        source=before_locale_fix((ROOT/'framework_addons/web/models/ir_http.py').read_text(encoding='utf-8')).encode()
        changed=b'        selected = request.httprequest.cookies.get("color_scheme")\n        return "dark" if selected == "dark" else "light"'
        self.assertEqual(source.count(changed),1)
        original=source.replace(changed,b'        return "light"',1)
        self.assertEqual(WEB_APPEARANCE_READER_PATH,'addons/web/models/ir_http.py')
        self.assertEqual(hashlib.sha256(source).hexdigest(),WEB_APPEARANCE_READER_AFTER)
        self.assertEqual(hashlib.sha256(original).hexdigest(),WEB_APPEARANCE_READER_BEFORE)

    def bootstrap_metadata_transition(self):
        from modular_platform.release_staging import WEB_BOOTSTRAP_VIEW_PATH,WEB_BOOTSTRAP_VIEW_BEFORE,WEB_BOOTSTRAP_VIEW_AFTER
        self.web_transition()
        self.base['inventory']['files'][WEB_BOOTSTRAP_VIEW_PATH]=WEB_BOOTSTRAP_VIEW_BEFORE
        self.runtime['inventory']['files'][WEB_BOOTSTRAP_VIEW_PATH]=WEB_BOOTSTRAP_VIEW_AFTER
        return WEB_BOOTSTRAP_VIEW_PATH

    def locale_reader_transition(self):
        from modular_platform.release_staging import WEB_LOCALE_READER_PATH,WEB_LOCALE_READER_BEFORE,WEB_LOCALE_READER_AFTER
        self.web_transition()
        self.base['inventory']['files'][WEB_LOCALE_READER_PATH]=WEB_LOCALE_READER_BEFORE
        self.runtime['inventory']['files'][WEB_LOCALE_READER_PATH]=WEB_LOCALE_READER_AFTER
        return WEB_LOCALE_READER_PATH

    def test_exact_locale_reader_is_reconstructed_and_forged_review_refuses(self):
        path=self.locale_reader_transition();bundle=self.prepare()
        validator=staged.StagedPlans.validator(self)
        validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle),self.document['state'])
        forged=copy.deepcopy(bundle)
        next(r for r in forged['operation_lock']['platform_source_diff'] if r['path']==path)['target_sha256']='8'*64
        forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock'])
        forged['plan_hash']=plan_hash(forged['plan']);forged['display']=_display(forged['plan'],forged['operation_lock'])
        with self.assertRaisesRegex(OperatorError,'reconstruction'):validator(forged)

    def test_locale_pair_does_not_admit_unknown_missing_or_other_backend(self):
        path=self.locale_reader_transition()
        for case in ('unknown_before','unknown_after','missing_before','missing_after','controller','other_model'):
            base=copy.deepcopy(self.base);runtime=copy.deepcopy(self.runtime)
            if case=='unknown_before':base['inventory']['files'][path]='0'*64
            elif case=='unknown_after':runtime['inventory']['files'][path]='0'*64
            elif case=='missing_before':base['inventory']['files'].pop(path)
            elif case=='missing_after':runtime['inventory']['files'].pop(path)
            else:runtime['inventory']['files'][{'controller':'addons/web/controllers/home.py','other_model':'addons/web/models/res_users.py'}[case]]='0'*64
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(base,runtime,self.descriptor)

    def test_locale_reader_requires_versioned_core_not_static_or_plugin_deploy(self):
        self.locale_reader_transition()
        with self.assertRaises(OperatorError):validate_platform_deploy(self.base,self.runtime,self.descriptor)
        with self.assertRaises(OperatorError):validate_plugin_core_stability(self.base,self.runtime)
        self.runtime['native_manifests']['web']['version']=self.base['native_manifests']['web']['version']
        with self.assertRaises(OperatorError):validate_core_upgrade(self.base,self.runtime,self.descriptor)

    def test_exact_bootstrap_metadata_is_reconstructed_and_forged_review_refuses(self):
        path=self.bootstrap_metadata_transition();bundle=self.prepare()
        row=next(r for r in bundle['operation_lock']['platform_source_diff'] if r['path']==path)
        self.assertEqual(row['target_sha256'],self.runtime['inventory']['files'][path])
        validator=staged.StagedPlans.validator(self)
        validator.observer.read=lambda:{'sites':[copy.deepcopy(self.site)],'runtime':copy.deepcopy(self.base)}
        self.assertEqual(validator(bundle),self.document['state'])
        forged=copy.deepcopy(bundle)
        next(r for r in forged['operation_lock']['platform_source_diff'] if r['path']==path)['target_sha256']='8'*64
        forged['plan']['dependency_lock_digest']=data_digest(forged['operation_lock'])
        forged['plan_hash']=plan_hash(forged['plan']);forged['display']=_display(forged['plan'],forged['operation_lock'])
        with self.assertRaisesRegex(OperatorError,'reconstruction'):validator(forged)

    def test_bootstrap_pair_does_not_admit_unknown_missing_or_other_backend_bytes(self):
        path=self.bootstrap_metadata_transition()
        for case in ('unknown_before','unknown_after','missing_before','missing_after','other_template','controller','model'):
            base=copy.deepcopy(self.base);runtime=copy.deepcopy(self.runtime)
            if case=='unknown_before':base['inventory']['files'][path]='0'*64
            elif case=='unknown_after':runtime['inventory']['files'][path]='0'*64
            elif case=='missing_before':base['inventory']['files'].pop(path)
            elif case=='missing_after':runtime['inventory']['files'].pop(path)
            else:runtime['inventory']['files'][{'other_template':'addons/web/views/other.xml','controller':'addons/web/controllers/home.py','model':'addons/web/models/ir_http.py'}[case]]='0'*64
            with self.subTest(case=case),self.assertRaises(OperatorError):validate_core_upgrade(base,runtime,self.descriptor)

    def test_bootstrap_metadata_requires_versioned_core_not_static_or_plugin_deploy(self):
        self.bootstrap_metadata_transition()
        with self.assertRaises(OperatorError):validate_platform_deploy(self.base,self.runtime,self.descriptor)
        with self.assertRaises(OperatorError):validate_plugin_core_stability(self.base,self.runtime)
        self.runtime['native_manifests']['web']['version']=self.base['native_manifests']['web']['version']
        with self.assertRaises(OperatorError):validate_core_upgrade(self.base,self.runtime,self.descriptor)

    def test_domain_validator_transition_requires_exact_controller_bytes(self):
        from modular_platform.release_staging import (
            WEB_DOMAIN_READER_PATH, WEB_DOMAIN_READER_BEFORE, WEB_DOMAIN_READER_AFTER,
        )

        self.web_transition()
        path = WEB_DOMAIN_READER_PATH
        self.base['inventory']['files'][path] = WEB_DOMAIN_READER_BEFORE
        self.runtime['inventory']['files'][path] = WEB_DOMAIN_READER_AFTER
        bundle = self.prepare()
        self.assertIn(dict(path=path, previous_sha256=WEB_DOMAIN_READER_BEFORE,
                           target_sha256=WEB_DOMAIN_READER_AFTER),
                      bundle['operation_lock']['platform_source_diff'])
        for source in (self.base, self.runtime):
            modified = copy.deepcopy(source)
            modified['inventory']['files'][path] = '0' * 64
            base = modified if source is self.base else self.base
            runtime = modified if source is self.runtime else self.runtime
            with self.assertRaises(OperatorError):
                validate_core_upgrade(base, runtime, self.descriptor)

if __name__=='__main__':unittest.main()
