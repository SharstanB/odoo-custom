import string
import random

from odoo import _, models, fields, api

class BasicCheat(models.Model):
    _name = 'cheat.basic'
    _description = 'Basic Cheat'

    char_field = fields.Char(string='Description', required=True)

    text_field = fields.Text(string='Complaint', required=True)

    boolean_field = fields.Boolean(string='Is is Urgent?')

    selection_field = fields.Selection(string='Complaint Type', selection=[('value1', 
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

    def action_show_sticky_notification(self):
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'type': 'danger', # valid values 'info', 'warning', 'danger'
                'title': _('This is a sticky notification'),
                'sticky': True,
                'message': _('This is the message'),
                'next': {'type': 'ir.actions.act_window_close'},
            },
        }
    