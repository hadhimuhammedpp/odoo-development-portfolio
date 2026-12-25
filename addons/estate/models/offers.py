from datetime import timedelta
from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class properties(models.Model):
    _name="offers.offers"
    _description = "details of offers"
    _rec_name = "property_id"
    _order = "price desc"


    price=fields.Float(string="price")
    status=fields.Selection([('accepted', 'Accepted'),('refused', 'Refused'),], copy=False)
    property_id=fields.Many2one('properties.properties', string="property")
    partner_id=fields.Many2one('res.partner', string="partner_id")
    property_type_id=fields.Many2one(related='property_id.property_types', string="property_type")

    # create_date=fields.Datetime(string="create_date", default=fields.Date.today())
    deadline=fields.Datetime(string="deadline", compute="compute_deadline", inverse="inverse_deadline")

    validity_date=fields.Integer(string="validity", default=7)

    @api.depends('validity_date','create_date')
    def compute_deadline(self):
        for record in self:
            if record.create_date:
                val = record.validity_date
                record.deadline = relativedelta(days=val) + record.create_date
            else:
                val = record.validity_date
                record.deadline = relativedelta(days=val) + fields.Datetime.now().date()
    def inverse_deadline(self):
        for record in self:
            if record.deadline:
                record.validity_date = (record.deadline.date() - record.create_date.date()).days

    def approvebuttonaction(self):
        for record in self:
            if 'accepted' not in record.property_id.offer_id.mapped('status'):
                record.status = 'accepted'
                record.property_id.selling_price = record.price
                record.property_id.buyer = record.partner_id




    _check_offerprice = models.Constraint(
        'CHECK(price > 0)',
        'the offer price should be positive')




    def rejectbuttonaction(self):
        for record in self:
            record.status = 'refused'



