from odoo import _, models, fields, api

class Estate(models.Model):
    _name = 'estate.basic'
    _description = 'Estate'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description', required=True)
    location = fields.Char(string='Location', required=True)
    price = fields.Float(string='Price', required=True)
    state = fields.Selection([
            ('new', 'New'), ('offer', 'Offer Received'), ('sold', 'Sold'),
        ], default='new')
    def action_mark_as_sold(self):
        for record in self:
            record.state = 'sold'
        return True

    def action_mark_as_available(self):
            for record in self:
                record.state = 'new'
            return True