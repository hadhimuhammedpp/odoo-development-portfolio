# -*- coding: utf-8 -*-
from odoo import api, fields, models

class MrRequestsLine(models.Model):

    _name = 'mr.requests.line'

    request_id = fields.Many2one('mr.requests',string='Request ID')
    quantity = fields.Integer(string="Quantity", default=1)
    material = fields.Many2one('product.product', string='Materials')
    po_it = fields.Selection([('po','PO'),('it','IT')], string='PO or IT')
    source=fields.Many2one('stock.location',string='Source')
    destination=fields.Many2one('stock.location',string='Destination')
    vendors=fields.Many2many('res.partner',string='Vendor')
