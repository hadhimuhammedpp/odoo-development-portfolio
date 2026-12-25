from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError
from odoo import Command

class DominatingWizard(models.TransientModel):
    _name = 'dominating.wizard'

    quotation_ids=fields.Many2many('sale.order', string='Quotations')
    dominating_quotation_id=fields.Many2one('sale.order', string='Dominating Quotation',
                                            domain="[('id', 'in', quotation_ids)]", required=True)

    def action_merge_quotations(self):
        dominating=self.dominating_quotation_id
        if len(self.quotation_ids)<2:
            raise UserError("You must have at least two quotations to merge")
        customers=self.quotation_ids.mapped('partner_id')
        if len(customers)!=1:
            raise UserError("You must have only one customer")
        for order in self.quotation_ids:
            if order.state != 'draft':
                raise UserError("You cannot merge quotations other than draft state")
        other_quotations = self.quotation_ids - self.dominating_quotation_id
        for quotation in other_quotations:
            for line in quotation.order_line:
                existing_line = dominating.order_line.filtered(lambda l: l.product_id == line.product_id)
                if existing_line:
                    existing_line.product_uom_qty += line.product_uom_qty
                else:
                    dominating.order_line = [Command.create({
                        'tax_ids': line.tax_ids,
                        'product_uom_qty': line.product_uom_qty,
                        'name': line.product_id.name,
                        'discount': line.discount,
                        'price_unit': line.price_unit,
                    })]

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'res_id': dominating.id,
            'view_mode': 'form',
            'target': 'current',
        }





