from odoo import api, fields, models
from odoo.exceptions import UserError

class ResPartner(models.Model):

    _inherit = 'purchase.order'

    attachment = fields.Boolean(string="Attachment", compute='compute_attachment')

    @api.depends()
    def compute_attachment(self):
        for record in self:
            record.attachment = self.env.company.require_attachments

    def button_confirm(self):
        for record in self:
            # param = self.env['ir.config_parameter'].sudo()
            # value = param.get_bool('attachments.require')
            if record.attachment:
                if record.amount_total > 1000:
                    attachments = self.env['ir.attachment'].search([('res_id', '=', self.id)])
                    if not attachments:
                        raise UserError('No attachment found for this purchase order')
                    elif attachments.mimetype not in ['application/pdf', 'image/png', 'image/jpeg']:
                        raise UserError('Attachment type not supported')
            return super().button_confirm()






