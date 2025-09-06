# models/material_request.py
from odoo import models, fields, api

class MaterialRequest(models.Model):
    _name = "material.request"
    _description = "Material Request for Project"
    project_id = fields.Many2one('construction.project', string="Project", ondelete='cascade')
    product_id = fields.Many2one('product.product', string="Material")
    qty = fields.Float(string="Quantity", default=1.0)
    uom_id = fields.Many2one('uom.uom', string="Unit of Measure", related='product_id.uom_id', readonly=True)
    unit_price = fields.Float(string="Unit Price")
    total_price = fields.Float(string="Total Price", compute='_compute_total')
    requested_by = fields.Many2one('res.users', string="Requested By")
    date = fields.Datetime(string="Request Date", default=fields.Datetime.now)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('requested', 'Requested'),
        ('done', 'Done')
    ], default='draft')

    @api.depends('qty', 'unit_price')
    def _compute_total(self):
        for rec in self:
            rec.total_price = rec.qty * rec.unit_price
