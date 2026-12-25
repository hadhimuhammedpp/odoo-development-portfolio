# -*- coding: utf-8 -*-
from odoo import api, fields, models, Command

class MrRequests(models.Model):

    _name = 'mr.requests'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'request_id'

    request_id = fields.Char(string="Request ID", default=lambda self: ('New'), tracking=True, readonly=True, copy=False)
    date=fields.Date(string="Date",tracking=True, default=fields.Date.today())
    user_id=fields.Many2one('res.users',string='User', default=lambda self: self.env.user.id, tracking=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    request_line_ids = fields.One2many(comodel_name='mr.requests.line',inverse_name='request_id', string="Request Lines")
    purchase_order_ids = fields.One2many(comodel_name='purchase.order',inverse_name='request_id')
    internal_transfer_ids = fields.One2many(comodel_name='stock.picking',inverse_name='transfer')
    state = fields.Selection([('new', 'New'), ('submitted', 'Submitted'), ('first_approved', 'First Approved'),
                              ('approved', 'Approved'), ('rejected', 'Rejected')],
                            string='State', default='new')
    purchase_order_count = fields.Integer(compute='compute_purchase_order_count')
    internal_transfer_count = fields.Integer(compute='compute_internal_transfer_count')

    # for sequence generation
    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get('name', 'New') == "New":
                val['request_id'] = self.env['ir.sequence'].next_by_code('mr.request.id')
        return super(MrRequests, self).create(vals)


    # approve button action
    def approve_button(self):
        for record in self:
            po_lines = record.request_line_ids.filtered(lambda l: l.po_it == 'po')
            it_lines = record.request_line_ids.filtered(lambda l: l.po_it == 'it')
            # IT Creation
            if it_lines:
                processed_lines = []
                for line in it_lines:
                    if line in processed_lines:
                        continue
                    order_lines_it = []
                    order_lines_it.append(Command.create({
                        'product_id': line.material.id,
                        'product_uom_qty': line.quantity,
                    }))
                    record.env['stock.picking'].create({
                        'partner_id': record.user_id.partner_id.id,
                        'picking_type_id': record.env.ref('stock.picking_type_internal').id,
                        'location_id': line.source.id,
                        'location_dest_id': line.destination.id,
                        'move_ids': order_lines_it,
                        'transfer':record.id
                    })
                    processed_lines += line
            # RFQ Creation
            vendors=record.request_line_ids.mapped('vendors')
            for vendor in vendors:
                vendor_lines = po_lines.filtered(lambda l: vendor in l.vendors)
                if vendor_lines:
                    order_lines = []
                    for line in vendor_lines:
                        order_lines.append({
                            'product_id': line.material.id,
                            'name': line.material.name,
                            'product_qty': line.quantity,
                            'price_unit': line.material.standard_price
                        })
                    record.env['purchase.order'].create({
                        'partner_id': vendor.id,
                        'company_id': record.company_id.id,
                        'order_line': [Command.create(val) for val in order_lines],
                        'request_id': record.id
                    })
        record.state = 'approved'

    def first_approve_button(self):
        for record in self:
            record.state = 'first_approved'
    def submit_button(self):
        for record in self:
            record.state = 'submitted'
    def reject_button(self):
        for record in self:
            record.state = 'rejected'

    # purchase orders smart button
    def purchase_orders(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'purchase orders',
            'res_model': 'purchase.order',
            'view_mode': 'list,form',
            'domain':([('request_id', '=', self.request_id)])
            }

    # internal transfers smart button
    def internal_transfers(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'internal transfers',
            'res_model': 'stock.picking',
            'view_mode': 'list,form',
            'domain': [('transfer', '=', self.id)]
        }

    def compute_purchase_order_count(self):
        for record in self:
            record.purchase_order_count = len(record.purchase_order_ids)

    def compute_internal_transfer_count(self):
        for record in self:
            record.internal_transfer_count = len(record.internal_transfer_ids)


