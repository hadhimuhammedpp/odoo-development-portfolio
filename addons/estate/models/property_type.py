from odoo import api, fields, models


class properties(models.Model):
    _name="settings.types"
    _description = "details of property types"
    _rec_name = 'name'
    _order = 'name'


    property_type_name= fields.One2many('properties.properties','property_types')
    description = fields.Char(string="description")
    name = fields.Char(string="Name")
    sequence = fields.Integer(string="Sequence", default=1)
    offer_ids = fields.One2many('offers.offers','property_type_id',string="Offers")
    offers_count=fields.Integer( string="Offer Count", compute='offer_count')

    @api.depends('offer_ids')
    def offer_count(self):
        for record in self:
            record.offers_count = len(record.offer_ids)



    _check_typename = models.Constraint(
        'unique (name)',
        "The property type name must be unique!",
    )