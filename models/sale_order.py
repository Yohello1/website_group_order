from odoo import models, fields

# Force Reload Comment

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    group_order_id = fields.Many2one('group.order', string='Group Order', readonly=True)
    group_order_user_name = fields.Char(string='Group Order Guest Name')
    group_order_user_phone = fields.Char(string='Group Order Guest Phone')
