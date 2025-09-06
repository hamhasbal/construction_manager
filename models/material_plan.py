# models/material_plan.py
from odoo import models, fields

class MaterialPlan(models.Model):
    _name = "material.plan"
    _description = "Planned Materials for Project"
    project_id = fields.Many2one('construction.project', string="Project", ondelete='cascade')
    material_name = fields.Char(string="Material")
    quantity = fields.Float(string="Quantity")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('planned', 'Planned'),
        ('ordered', 'Ordered'),
        ('received', 'Received')
    ], default='draft')
    notes = fields.Text(string="Notes")
