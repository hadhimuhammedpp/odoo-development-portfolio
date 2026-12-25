# -*- coding: utf-8 -*-
from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

class ResPartner(models.Model):

    _inherit = 'sale.order'

    due_amount_warning_text = fields.Char(compute='compute_due_warning_text', store=True)

    @api.depends('partner_id','partner_id.warning_amount','partner_id.invoice_ids')
    def compute_due_warning_text(self):
        for record in self:
            a = sum(record.partner_id.invoice_ids.mapped('amount_residual_signed'))
            if record.partner_id.warning_amount < a and record.partner_id.active_credit_limit:
                record.due_amount_warning_text = f"Warning! Total due for this customer is {a}"
            else:
                record.due_amount_warning_text = ""


    def action_confirm(self):
        template = self.env.ref('due_amount_warning.mail_template_sale_order_reject')
        for record in self:
            if record.partner_id.active_credit_limit:
                if record.amount_total > record.partner_id.blocking_amount:
                    template.send_mail(record.id, force_send=True)
                    break
                else:
                    pass
            else:
                pass
            return super().action_confirm()




