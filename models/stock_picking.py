from odoo import models, fields, api

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    defect_ids = fields.One2many('batch.defect', 'batch_id', string='Defects')
    defect_count = fields.Integer(compute='_compute_defect_count', string='Defect Count')

    def _compute_defect_count(self):
        for picking in self:
            picking.defect_count = len(picking.defect_ids)

    def action_view_defects(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Batch Defects',
            'view_mode': 'tree,form',
            'res_model': 'batch.defect',
            'domain': [('batch_id', '=', self.id)],
            'context': {'default_batch_id': self.id},
        }

    def action_defect_hotspots(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Defect Hotspots',
            'view_mode': 'pivot,tree',
            'res_model': 'batch.defect',
            'domain': [('batch_id', '=', self.id)],
            'context': {
                'group_by': ['machine_id', 'defect_type'],
                'default_batch_id': self.id
            },
        }