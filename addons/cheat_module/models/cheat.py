import string
import random

from odoo import _, models, fields, api

class BasicCheat(models.Model):
    _name = 'basic.cheat'
    char_field = fields.Char(string='Char Field', required=True)

    text_field = fields.Text(string='Text Field', required=True)

    boolean_field = fields.Boolean(string='Boolean Field')

    selection_field = fields.Selection(string='Selection Field', selection=[('value1', 
                                                                             'Item 1'), ('value2', 'Item 2')])

    computed_field = fields.Boolean(string='Computed Field', compute='_compute_computed_field', store=True)

    @api.depends('boolean_field')
    def _compute_computed_field(self):
        for record in self:
            record.computed_field = record.boolean_field
    def random_string(self):
        return ''.join(random.choice(string.ascii_letters) for i in range(10))

    def action_set_char_field_value(self):
        for record in self:
            record.char_field = _('Random Value: %s') % self.random_string()
        return True