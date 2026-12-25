from odoo import api, fields, models


class properties(models.Model):
    _name = "settings.tags"
    _description = "details of property tags"
    _order = "name"

    name = fields.Char(string="property tag name", required=True)
    color = fields.Integer(string="tag color")


    _check_tag = models.Constraint(
        'unique (name)',
        "The property tag must be unique!",
    )

