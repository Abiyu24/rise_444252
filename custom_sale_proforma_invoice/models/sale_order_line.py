from odoo import models, fields, api, _

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'


    # hs_code = fields.Char(string='HS Code', store=True)
    hs_code = fields.Char(related='product_id.hs_code', string='HS Code', store=True, readonly=False)
    shelf_life_id = fields.Many2one('product.shelf.life', string="Shelf Life",
                                    store=True)
  
    show_custom_fields = fields.Boolean(string="Show Hs and shelf life ")
   
    @api.onchange('product_id')
    def _onchange_product_id_set_fields(self):
        for line in self:
            product = line.product_id
            if product:
                # Only set if hs_code is empty, so manual input is preserved
                if not line.hs_code:
                    line.hs_code = product.hs_code
                if not line.shelf_life_id:
                    line.shelf_life_id = product.shelf_life_id
            else:
                if not line.hs_code:
                    line.hs_code = False
                if not line.shelf_life_id:
                    line.shelf_life_id = False

class ProductShelfLife(models.Model):
    _name = 'product.shelf.life'
    _description = 'Product Shelf Life'

    name = fields.Char(string='Shelf Life Name', required=True)
    duration = fields.Integer(string='Duration (days)', help='Shelf life duration in days')

