from odoo import api, fields, models
from odoo.exceptions import UserError

class ProjectTask(models.Model):
    _inherit = 'project.task'

    hours_per_day=fields.Integer(string='Hours Per Day')

    @api.constrains('timesheet_ids')
    def check_hours_per_day(self):
        for record in self:
            for line in record.timesheet_ids:
                partner_id = line.employee_id
                date = line.date
                timesheets = (line.filtered(lambda t: t.task_id.id == record.id and t.date == date and t.employee_id == partner_id))
                total_hours = sum(timesheets.mapped('unit_amount'))
                if total_hours > record.hours_per_day:
                    raise UserError('the daily limit has been exceeded!')


