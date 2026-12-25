
from odoo import fields, models, api
from dateutil.relativedelta import relativedelta
from odoo.exceptions import UserError

class properties(models.Model):
    _name="properties.properties"
    _description = "details of properties"
    _order = "id desc"

    name = fields.Char(string="Property Name")
    property_address = fields.Text(string="Property Address")
    postal_code = fields.Integer(string="Postal Code")
    description=fields.Char(string="Description")
    expected_price = fields.Float(string="Expected Price")
    bedrooms = fields.Integer(string="Bedrooms", default=2)
    bathrooms = fields.Integer(string="Bathrooms")
    gardens = fields.Boolean(string="Garden", onchange="onchange_gardens")
    active = fields.Boolean(string="Active")
    available_from = fields.Datetime(string="Available from", default=fields.Datetime.now() + relativedelta(months=+3), copy=False)
    selling_price = fields.Float(string="Selling Price", default=0, copy=False)
    living_area = fields.Integer(string="Living Area")
    garage= fields.Boolean(string="Garage")
    status = fields.Selection([('New','new'),('Offer recieved','offer_recieved'),('Offer Accepted','offer_accepted'),('Sold','sold'),('Cancelled','cancelled')],string='Status', default='New', copy=False)
    active=fields.Boolean(string="Active", default=True)
    garden_orientation = fields.Selection([('select','Select'),('north','North'),('south','South'),('west','West'),('east','East')], string="Garden Orientation")
    garden_area = fields.Float(string="Garden Area")
    facades = fields.Integer(string="Facades")
    property_types = fields.Many2one('settings.types', string="Property Types")
    salesman = fields.Many2one('res.users', string="Salesman", default=lambda self: self.env.user.id )
    buyer = fields.Many2one('res.partner', string="Buyer")
    property_tags = fields.Many2many('settings.tags', string="Property Tags")
    offer_id = fields.One2many('offers.offers',inverse_name='property_id', string="Offer")
    total_area = fields.Integer(string="Total Area", compute="compute_total_area", readonly=True)
    best_price = fields.Float(string="Best Price", compute="compute_best_price")

    @api.depends('living_area', 'garden_area')
    def compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('offer_id')
    def compute_best_price(self):
        for record in self:
            record.best_price = max(record.offer_id.mapped('price'),default='0.0')

    @api.onchange('gardens')
    def onchange_gardens(self):
        for record in self:
            if record.gardens:
                record.garden_area = 10
                record.garden_orientation = 'north'
            else:
                record.garden_area = 0
                record.garden_orientation = None

    def sellbuttonaction(self):
        for record in self:
            if record.status != 'Cancelled':
                record.status = 'Sold'
            else:
                raise UserError ('cancelled property cannot be sold')

    def cancelbuttonaction(self):
        for record in self:
            if record.status != 'Sold':
                record.status = 'Cancelled'
            else:
                raise UserError ('sold property cannot be cancelled')

    _check_expectedprice = models.Constraint(
        'CHECK(expected_price >= 0)',
        'the expected price should be positive')

    _check_sellingprice = models.Constraint(
        'CHECK(selling_price >= 0)',
        'the selling price should be positive')

    @api.constrains('expected_price', 'selling_price')
    def check_pricedifference(self):
        for record in self:
            if record.selling_price != 0:
                if record.selling_price < record.expected_price * 0.9:
                    raise UserError('must be greater than 90% of expected price')

    @api.ondelete(at_uninstall=False)
    def cannot_delete(self):
        if self.status not in ['New','Cancelled']:
            raise UserError("Can't delete with this state")

