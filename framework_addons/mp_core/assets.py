"""Use the active image identity for the installed stock client's RTL CSS."""

from hashlib import sha256

from odoo import models
from odoo.addons.base.models.assetsbundle import AssetsBundle
from odoo.addons.mp_identity.release import image_inventory_digest, stock_webclient_default

from modular_platform.prepare_assets import STOCK_RTL_BUNDLES


class StockRTLBundle(AssetsBundle):
    def get_version(self, asset_type):
        identity = ':'.join((image_inventory_digest(), self.name, asset_type, self.get_checksum(asset_type)))
        return sha256(identity.encode()).hexdigest()


class IrQWeb(models.AbstractModel):
    _inherit = 'ir.qweb'
    _mp_stock_rtl_assets = True

    def _get_asset_bundle(self, bundle_name, css=True, js=True, debug_assets=False,
                          rtl=False, assets_params=None, autoprefix=False):
        if (rtl and css and not js and not debug_assets and bundle_name in STOCK_RTL_BUNDLES
                and stock_webclient_default()):
            if assets_params is None:
                assets_params = self.env['ir.asset']._get_asset_params()
            files, external = self._get_asset_content(bundle_name, assets_params)
            return StockRTLBundle(bundle_name, files, external, env=self.env, css=css, js=js,
                                  debug_assets=debug_assets, rtl=rtl, assets_params=assets_params,
                                  autoprefix=autoprefix)
        return super()._get_asset_bundle(bundle_name, css=css, js=js, debug_assets=debug_assets,
                                         rtl=rtl, assets_params=assets_params, autoprefix=autoprefix)
