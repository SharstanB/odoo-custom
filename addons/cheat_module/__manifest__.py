{
    'name': 'Cheat Module',
    'version': '1.0',
    'summary': 'Basic custom module',
    'description': 'A basic Odoo custom module.',
    'category': 'Customizations',
    'website' : 'https://www.odoo.com/app/cheat',
    'author': '',
    'depends': [ 
             'base',
             'base_setup' 
             ],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_view.xml',
        'views/cheat_view.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'Other proprietary',
}
