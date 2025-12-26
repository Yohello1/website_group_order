{
    'name': 'Website Group Order',
    'version': '19.0.1.0.6',
    'summary': 'Allow website orders to be linked to a group order via code',
    'category': 'Website/Website',
    'depends': ['website_sale', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/group_order_views.xml',
        'views/website_sale_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'website_group_order/static/src/js/website_group_order.js',
        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
