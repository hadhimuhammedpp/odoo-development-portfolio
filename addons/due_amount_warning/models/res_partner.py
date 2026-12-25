# -*- coding: utf-8 -*-
from odoo import api, fields, models

class ResPartner(models.Model):

    _inherit = 'res.partner'

    active_credit_limit=fields.Boolean(company_dependent=True)
    warning_amount = fields.Float(default=0.0, company_dependent=True)
    blocking_amount = fields.Float(default=0.0, company_dependent=True)