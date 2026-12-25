# -*- coding: utf-8 -*-
from odoo import api, fields, models

class PurchaseOrder(models.Model):

    _inherit = 'purchase.order'

    request_id = fields.Many2one('mr.requests')
