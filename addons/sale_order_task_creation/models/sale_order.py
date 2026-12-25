# -*- coding: utf-8 -*-
from odoo import api, fields, models,Command

class SaleOrder(models.Model):

    _inherit = 'sale.order'

    project = fields.Many2one(comodel_name='project.project', string='Project')
    check = fields.Boolean(default=True)

    def create_task(self):
        for record in self:
            product_count = {}
            for line in record.order_line:
                product_id = line.product_id.id
                if product_id in product_count:
                    product_count[product_id] += 1
                else:
                    product_count[product_id] = 1
            order_lines = []
            added_products = []
            child_lines = []
            for line in record.order_line.sorted('price_subtotal', reverse=True):
                product_id = line.product_id.id
                if product_id not in added_products:

                    if product_count[product_id] == 1:
                        order_lines.append(Command.create({
                            'name': f"{line.product_id.name}-{line.product_uom_qty}",
                        }))

                    elif product_count[product_id] > 1:
                        for dup_line in record.order_line:
                            if dup_line.product_id.id == product_id:
                                child_lines.append(Command.create({
                                    'name': f"{dup_line.product_id.name}-{dup_line.product_uom_qty}",
                                }))
                        order_lines.append(Command.create({
                        'name': line.product_id.name,
                        'child_ids': child_lines,
            }))
                    added_products.append(product_id)
            self.env['project.task'].create({
                'project_id': record.project.id,
                'name': "SO/" + f"{record.name}" + f"-{record.partner_id.name}",
                'description': record.partner_id.name,
                'child_ids': order_lines
            })
            record.check = False
            record.project_id = record.project.id
            return {
                'type': 'ir.actions.act_window',
                'name': 'project tasks',
                'res_model': 'project.project',
                'res_id': self.project.id,
                'view_mode': 'form',
            }













