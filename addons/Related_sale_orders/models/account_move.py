from odoo import api, fields, models, Command

class RelatedSaleOrders(models.Model):
    _inherit = 'account.move'

    related_so=fields.Many2many('sale.order',
                               string='Related Sale Orders',
                                domain=[('invoice_status','=','to invoice')])

    @api.onchange('related_so')
    def sale_order_lines(self):
        for record in self:
            for i in record.related_so:
                lines = record.related_so.mapped('order_line')
                print(i.invoice_status)
                for rec in lines:
                    record.invoice_line_ids = [Command.create({
                                                               'product_id': rec.product_id,
                                                               'quantity': rec.product_uom_qty,
                                                               'price_unit': rec.price_unit
                                                               })]


    def action_post(self):
        result = super().action_post()
        for record in self.related_so:
            print(record)
            if record.invoice_status == 'to invoice':
                record.invoice_status = 'invoiced'
        return result
