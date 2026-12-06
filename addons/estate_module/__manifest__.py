{
    'name': "estate_module",
    'version': '1.0',
    'summary': "Real Estate Management",  
    'description': "Manage real estate properties, agents, and sales.",
    'depends': ['base'],
    'category': 'Customizations',
    'website' : 'https://www.odoo.com/app/cheat',
    'author': '',
   # data files always loaded at installation
    'data': [
           "security/ir.access.csv",
           "views/estate_view.xml"],
    'application': True,
    'installable': True,  

}

