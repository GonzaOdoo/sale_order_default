from odoo import models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _prepare_invoice(self):
        vals = super()._prepare_invoice()
        defaults = self.env['ir.default']._get_model_defaults(
            'account.move', condition='move_type=out_invoice',
        )
        for fname, value in defaults.items():
            if not vals.get(fname):
                vals[fname] = value
        return vals