from odoo import models, fields, api

class BatchDefect(models.Model):
    _name = 'batch.defect'
    _description = 'Production Batch Defect'
    
    name = fields.Char(string='Reference', default='New')
    batch_id = fields.Many2one(
        'stock.picking', 
        string='Production Batch',
        required=True,
        ondelete='cascade'
    )
    defect_type = fields.Selection(
        [('crack', 'Crack'),
         ('bubble', 'Bubble'),
         ('misalignment', 'Misalignment'),
         ('other', 'Other')],
        string='Defect Type',
        required=True,
        default='crack'
    )
    
    # Modified machine_id field to handle missing maintenance module
    machine_id = fields.Many2one(
        'maintenance.equipment',
        string='Machine',
        default=lambda self: self.env['maintenance.equipment'].search([], limit=1) if 'maintenance.equipment' in self.env else False
    )
    
    # Modified operator_id field
    operator_id = fields.Many2one(
        'hr.employee',
        string='Operator',
        default=lambda self: self.env['hr.employee'].search([], limit=1)
    )
    
    priority = fields.Selection(
        [('critical', 'Critical'),
         ('major', 'Major'),
         ('minor', 'Minor')],
        string='Priority',
        default='minor'
    )
    state = fields.Selection(
        [('reported', 'Reported'),
         ('investigating', 'Investigating'),
         ('resolved', 'Resolved')],
        string='Status',
        default='reported'
    )
    description = fields.Text(string='Description')
    resolution_notes = fields.Text(string='Resolution Notes')
    date_reported = fields.Datetime(
        string='Reported Date',
        default=fields.Datetime.now
    )
    date_resolved = fields.Datetime(string='Resolved Date')

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('batch.defect') or 'New'
        return super().create(vals)