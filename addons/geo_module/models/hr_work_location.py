from odoo import fields, models

class HrWorkLocation(models.Model):
    _inherit = 'hr.work.location'

    lon = fields.Float(string='Longitude', required=True)
    lat = fields.Float(string='Latitude', required=True)

    geo_mode = fields.Selection(
    [("radius", "Circle (center + radius)"),
     ("polygon", "Building outline")],
    string="Geo Mode",
    default="radius",
    required=True)
    geo_radius = fields.Integer(string='Geo Radius', required=True, default=100)
    geo_polygon = fields.Text(string='Geo Polygon', required=False)
    geo_tolerance = fields.Integer(string='Geo Tolerance', required=True, default=10)
