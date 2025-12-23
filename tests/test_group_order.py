from odoo.tests import fields, TransactionCase

class TestGroupOrder(TransactionCase):

    def setUp(self):
        super(TestGroupOrder, self).setUp()
        self.partner = self.env['res.partner'].create({'name': 'Test Company'})
        self.group_order = self.env['group.order'].create({
            'name': 'Test Lunch',
            'code': 'TESTLUNCH',
            'partner_id': self.partner.id,
            'state': 'open'
        })
        self.product = self.env['product.product'].create({
            'name': 'Pizza',
            'list_price': 10.0,
        })
        self.user_partner = self.env['res.partner'].create({'name': 'Hungry User'})

    def test_group_order_link_and_invoice(self):
        # Create a sale order
        order = self.env['sale.order'].create({
            'partner_id': self.user_partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 2,
            })]
        })
        
        # Link to group order logic (normally done by controller)
        order.write({'group_order_id': self.group_order.id})
        order.action_confirm()

        self.assertEqual(order.group_order_id, self.group_order)
        self.assertIn(order, self.group_order.order_ids)

        # Create invoice from group order
        invoice_action = self.group_order.action_create_invoice()
        
        self.assertTrue(self.group_order.invoice_id)
        self.assertEqual(self.group_order.state, 'invoiced')
        
        invoice = self.env['account.move'].browse(invoice_action['res_id'])
        self.assertEqual(invoice.partner_id, self.partner)
        self.assertEqual(len(invoice.invoice_line_ids), 1)
        self.assertEqual(invoice.amount_total, 20.0)
        self.assertIn('Test Lunch', invoice.invoice_origin)

    def test_group_order_code_unique(self):
        with self.assertRaises(Exception):
             self.env['group.order'].create({
                'name': 'Duplicate',
                'code': 'TESTLUNCH', # Same code
                'partner_id': self.partner.id,
            })
