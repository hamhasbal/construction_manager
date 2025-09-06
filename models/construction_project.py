# models/construction_project.py
from odoo import models, fields, api

class ConstructionProject(models.Model):
    _name = "construction.project"
    _description = "Construction Project"
    name = fields.Char(string="Project Name", required=True)
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    state = fields.Selection([
        ('draft', 'Planned'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ], default='draft')
    sale_value = fields.Float(string="Contract Value", help="Planned revenue from this project")

    # Relations to other records
    material_plan_ids = fields.One2many('material.plan', 'project_id', string="Material Plans")
    material_request_ids = fields.One2many('material.request', 'project_id', string="Material Requests")
    labour_ids = fields.One2many('labour', 'project_id', string="Labour Entries")
    expense_ids = fields.One2many('expense', 'project_id', string="Other Expenses")

    # Computed cost fields
    material_cost = fields.Float(string="Total Material Cost", compute='_compute_costs')
    labour_cost = fields.Float(string="Total Labour Cost", compute='_compute_costs')
    expense_cost = fields.Float(string="Total Expenses", compute='_compute_costs')
    profit = fields.Float(string="Profit", compute='_compute_profit')

    @api.depends('material_request_ids.qty', 'material_request_ids.unit_price',
                 'labour_ids.hours', 'labour_ids.hourly_rate', 'expense_ids.amount')
    def _compute_costs(self):
        for rec in self:
            # Sum of material request costs (qty * unit_price)
            rec.material_cost = sum(l.qty * l.unit_price for l in rec.material_request_ids)
            # Sum of labour costs
            rec.labour_cost = sum(l.hours * l.hourly_rate for l in rec.labour_ids)
            # Sum of other expenses
            rec.expense_cost = sum(e.amount for e in rec.expense_ids)

    @api.depends('sale_value', 'material_cost', 'labour_cost', 'expense_cost')
    def _compute_profit(self):
        for rec in self:
            # Profit = revenue - (material + labour + other expenses)
            rec.profit = rec.sale_value - (rec.material_cost + rec.labour_cost + rec.expense_cost)
