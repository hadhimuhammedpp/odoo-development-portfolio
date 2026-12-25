from odoo import api, fields, models, tools

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    average_cost=fields.Float(string='Average cost', default=0, compute="compute_average_cost")

    @api.depends()
    def compute_average_cost(self):
        for record in self:
            purchase_line = self.env['purchase.order.line'].search([('product_id.product_tmpl_id', '=', record.id)]).filtered(lambda line: line.order_id.state == 'purchase')
            if purchase_line:
                record.average_cost = (sum(purchase_line.mapped('price_subtotal')) / sum(purchase_line.mapped('product_uom_qty')))
            else:
                record.average_cost = 0

