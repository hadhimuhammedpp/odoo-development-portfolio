# -*- coding: utf-8 -*-
from odoo import api, fields, models

class StockPicking(models.Model):

    _inherit = 'stock.picking'

    transfer = fields.Many2one('mr.requests')
