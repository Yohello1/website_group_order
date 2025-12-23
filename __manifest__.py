{
    'name': 'Website Group Order',
    'version': '1.2',
    'summary': 'Allow website orders to be linked to a group order via code',
    'category': 'Website/Website',
    'depends': ['website_sale', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/group_order_views.xml',
        'views/website_sale_templates.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
