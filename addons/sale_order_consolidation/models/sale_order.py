# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class SaleOrder(models.Model):

    _inherit = 'sale.order'

    @api.depends('model')
    def create_dominating_quotation(self):
        active_ids = self.env.context.get('active_ids', [])
        selected_records = self.env['sale.order'].browse(active_ids).ids
        if len(self) < 2:
            raise UserError("You must have at least two quotations to merge")
        customers=self.partner_id
        if len(customers) != 1:
            raise UserError("You must have only one customer")
        for order in self:
            if order.state != 'draft':
                raise UserError("You cannot merge quotations other than draft state")
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Dominating Quotation',
            'res_model': 'dominating.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_quotation_ids': self.ids}
        }





