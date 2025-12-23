from odoo import http, _
from odoo.http import request
from odoo.addons.website_sale.controllers.main import WebsiteSale

class WebsiteGroupOrder(WebsiteSale):

    @http.route(['/shop/group_order/check_code'], type='json', auth="public", methods=['POST'], website=True)
    def check_group_code(self, code):
        group = request.env['group.order'].sudo().search([('code', '=', code), ('state', '=', 'open')], limit=1)
        if group:
            return {'valid': True, 'name': group.name, 'id': group.id}
        return {'valid': False, 'error': _('Invalid or closed Group Order Code')}

    @http.route(['/shop/group_order/pay'], type='http', auth="public", methods=['POST'], website=True)
    def pay_with_group_code(self, group_code, user_name=None, user_phone=None, **post):
        order = request.website.sale_get_order()
        if not order: # Removed state check to be safe, though usually draft/sent
            return request.redirect('/shop/cart')

        group = request.env['group.order'].sudo().search([('code', '=', group_code), ('state', '=', 'open')], limit=1)
        if not group:
            return request.redirect('/shop/cart?error=Invalid Group Code')

        # Link order to group and assign to Group Partner (Company)
        # We assign the order to the company so it can be invoiced to them.
        values = {
            'group_order_id': group.id,
            'partner_id': group.partner_id.id,
            'partner_invoice_id': group.partner_id.id,
            'partner_shipping_id': group.partner_id.id,
            'group_order_user_name': user_name,
            'group_order_user_phone': user_phone,
        }
        order.sudo().write(values)

        # Confirm order (bypass payment)
        order.sudo().action_confirm()
        
        # Clean session
        request.session['sale_last_order_id'] = order.id
        request.website.sale_reset()

        return request.redirect('/shop/confirmation')
