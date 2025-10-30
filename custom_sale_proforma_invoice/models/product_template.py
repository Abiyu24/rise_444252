from odoo import models, fields, api, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    
    #HS_code = fields.Many2one('product.hse.code',string="HS Code")
    hs_code = fields.Char(string="HS Code")
    manufacturer_id= fields.Many2one('rise.manufacturer', string="Manufacturer")
    shelf_life_id = fields.Many2one('product.shelf.life', string='Shelf Life')
