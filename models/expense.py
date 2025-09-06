# models/expense.py
from odoo import models, fields

class Expense(models.Model):
    _name = "expense"
    _description = "Project Expense"
    name = fields.Char(string="Description")
    project_id = fields.Many2one('construction.project', string="Project", ondelete='cascade')
    date = fields.Date(string="Expense Date", default=fields.Date.today)
    amount = fields.Float(string="Amount")
    category = fields.Char(string="Category")
