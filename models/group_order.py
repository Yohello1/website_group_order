from odoo import models, fields, api, _

class GroupOrder(models.Model):
    _name = 'group.order'
    _description = 'Group Order'

    name = fields.Char(string='Group Name', required=True)
    code = fields.Char(string='Group Code', required=True, copy=False)
    partner_id = fields.Many2one('res.partner', string='Company/Payer', required=True)
    state = fields.Selection([
        ('open', 'Open'),
        ('closed', 'Closed'),
        ('invoiced', 'Invoiced')
    ], string='Status', default='open', required=True)
    
    order_ids = fields.One2many('sale.order', 'group_order_id', string='Orders')
    invoice_id = fields.Many2one('account.move', string='Invoice', readonly=True)

    _sql_constraints = [
        ('code_uniq', 'unique (code)', 'The Group Code must be unique!')
    ]

    def action_create_invoice(self):
        """
        Consolidate all orders into a single invoice for the partner_id.
        """
        self.ensure_one()
        if not self.order_ids:
            return
        
        # Gather all order lines
        invoice_lines = []
        for order in self.order_ids:
            if order.invoice_status == 'to invoice':
                 # We might need to handle this carefully to avoid double invoicing if standard flow is used.
                 # But here we are bypassing standard invoice flow probably.
                 pass
            
            for line in order.order_line:
                if line.display_type:
                     continue # Skip section/notes for now or handle them
                
                invoice_lines.append((0, 0, {
                    'product_id': line.product_id.id,
                    'name': f"{order.name} - {line.name}", # Add order ref to description
                    'quantity': line.product_uom_qty,
                    'price_unit': line.price_unit,
                    'tax_ids': [(6, 0, line.tax_ids.ids)],
                    'sale_line_ids': [(6, 0, [line.id])], # Link back to sale line
                }))

        if not invoice_lines:
            return

        move = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner_id.id,
            'invoice_line_ids': invoice_lines,
            'invoice_origin': self.name,
        })
        
        self.invoice_id = move.id
        self.state = 'invoiced'
        
        return {
            'name': _('Invoice'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': move.id,
            'view_mode': 'form',
        }
