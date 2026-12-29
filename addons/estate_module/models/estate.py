from shutil import which

from odoo import _, models, fields, api

class Estate(models.Model): # this will generate a table in database with the name estate_basic because it takes it from name attribute of the class and replaces the dot with underscore
    _name = 'estate.basic' # is required and defines the name for the model in the Odoo system
    _description = 'Estate'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description', required=True)
    location = fields.Char(string='Location', required=True)
    price = fields.Float(string='Price', required=True)
    bedrooms = fields.Integer(string='Bedrooms', required=True)
    living_area = fields.Integer(string='Living Area', required=True)
    facades = fields.Integer(string='Facades', required=True)
    garage = fields.Boolean(string='Garage', required=True)
    garden_orientation = fields.Selection([
        ('north', 'North'), ('south', 'South'), ('east', 'East'), ('west', 'West'),
    ], string='Garden Orientation', required=True)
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