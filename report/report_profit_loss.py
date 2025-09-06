# construction_manager/report/report_profit_loss.py
from odoo import api, models

class ReportProfitLoss(models.AbstractModel):
    _name = 'report.construction_manager.report_profit_loss'
    _description = 'Project Profit and Loss Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['construction.project'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'construction.project',
            'docs': docs,
        }
