from odoo import models, fields

class ResCompany(models.Model):

   _inherit = 'res.company'

   require_attachments = fields.Boolean(string="require_attachments")

