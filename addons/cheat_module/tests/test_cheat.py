from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestBasicCheat(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Cheat = cls.env['cheat.basic']
        cls.cheats = cls.Cheat.create([
            {'char_field': 'first', 'text_field': 'one'},
            {'char_field': 'second', 'text_field': 'two'},
        ])

    def test_random_string(self):
        value = self.Cheat.random_string()
        self.assertEqual(len(value), 10)
        self.assertTrue(value.isalpha() and value.isascii())

    def test_action_set_char_field_value(self):
        result = self.cheats.action_set_char_field_value()

        self.assertIs(result, True)
        for record in self.cheats:
            self.assertTrue(record.char_field.startswith('Random Value: '))
            self.assertEqual(len(record.char_field.removeprefix('Random Value: ')), 10)
        # each record gets its own random value
        self.assertNotEqual(self.cheats[0].char_field, self.cheats[1].char_field)

    def test_action_show_sticky_notification(self):
        action = self.cheats[0].action_show_sticky_notification()

        self.assertEqual(action['type'], 'ir.actions.client')
        self.assertEqual(action['tag'], 'display_notification')
        params = action['params']
        self.assertEqual(params['type'], 'danger')
        self.assertTrue(params['sticky'])
        self.assertTrue(params['title'])
        self.assertTrue(params['message'])
        self.assertEqual(params['next'], {'type': 'ir.actions.act_window_close'})

    def test_computed_field_follows_boolean_field(self):
        record = self.cheats[0]
        self.assertFalse(record.computed_field)
        record.boolean_field = True
        self.assertTrue(record.computed_field)
        record.boolean_field = False
        self.assertFalse(record.computed_field)
