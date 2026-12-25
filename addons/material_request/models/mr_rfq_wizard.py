from odoo import api, fields, models, Command
from odoo.exceptions import UserError, ValidationError, AccessError

class MrRfqWizard(models.TransientModel):

    _name = 'mr.rfq.wizard'

    request_id = fields.Many2one('mr.requests',string='Material Request')
    vendor_ids=fields.Many2many('res.partner',string='Vendors')

    def action_create_rfq(self):
        po_lines = self.request_id.request_line_ids.filtered(lambda l: l.po_it == 'po')
        it_lines = self.request_id.request_line_ids.filtered(lambda l: l.po_it == 'it')

        # IT Creation
        processed_lines = []
        for line in it_lines:
            if line in processed_lines:
                continue
            order_lines_it=[]
            order_lines_it.append(Command.create({
                'product_id': line.material.id,
                'product_uom_qty':line.quantity,
                }))
            self.env['stock.picking'].create({
                'partner_id': self.request_id.user_id.partner_id.id,
                'picking_type_id': self.env.ref('stock.picking_type_internal').id,
                'location_id': line.source.id,
                'location_dest_id': line.destination.id,
                'move_ids': order_lines_it,
            })
            processed_lines += line

        # RFQ Creation
        if po_lines:
            if self.vendor_ids:
                for vendor in self.vendor_ids:
                    order_lines = []
                    for line in po_lines:
                        order_lines.append({
                            'product_id': line.material.id,
                            'name': line.material.name,
                            'product_qty': line.quantity,
                            'price_unit': line.material.standard_price
                        })
                    self.env['purchase.order'].create({
                        'partner_id': vendor.id,
                        'company_id': self.request_id.company_id.id,
                        'order_line': [Command.create(val) for val in order_lines]
                    })
                self.request_id.state = 'approved'
            else:
                raise UserError('You must have vendors to approve this materials.')
