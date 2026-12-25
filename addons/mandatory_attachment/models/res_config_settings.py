from odoo import models, fields
class ResConfigSettings(models.TransientModel):

   _inherit = 'res.config.settings'

   require_attachments = fields.Boolean(related='company_id.require_attachments', readonly=False)
