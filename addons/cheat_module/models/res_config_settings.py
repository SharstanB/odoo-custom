from odoo import _, api, fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    cheat_setting = fields.Boolean(string='Cheat Setting')   

    
class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    cheat_setting = fields.Boolean(related='company_id.cheat_setting', readonly=False)