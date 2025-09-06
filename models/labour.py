# models/labour.py
from odoo import models, fields, api

class Labour(models.Model):
    _name = "labour"
    _description = "Labour Entry for Project"
    name = fields.Char(string="Description")
    project_id = fields.Many2one('construction.project', string="Project", ondelete='cascade')
    employee_id = fields.Many2one('hr.employee', string="Employee")
    date = fields.Date(string="Date", default=fields.Date.today)
    hours = fields.Float(string="Hours", default=1.0)
    hourly_rate = fields.Float(string="Hourly Rate")
    total_cost = fields.Float(string="Total Cost", compute='_compute_total')

    @api.depends('hours', 'hourly_rate')
    def _compute_total(self):
        for rec in self:
            rec.total_cost = rec.hours * rec.hourly_rate
