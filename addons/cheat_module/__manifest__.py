{
    'name': 'Cheat Module',
    'version': '1.0',
    'summary': 'Basic custom module',
    'description': 'A basic Odoo custom module.',
    'category': 'Customizations',
    'author': '',
    'depends': [ 
             'base',
             'base_setup' 
             ],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_views.xml',
        'views/cheat_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'Other proprietary',
}
