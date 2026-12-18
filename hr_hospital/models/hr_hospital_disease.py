from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrHospitalDisease(models.Model):
    _name = 'hr.hospital.disease'
    _description = 'Хвороба'

    name = fields.Char(required=True)
    _parent_name = 'parent_id'
    _parent_store = True
    _order = 'complete_name'

    parent_id = fields.Many2one(
        comodel_name='hr.hospital.disease',
        string='Батьківський елемент',
        index=True,
        ondelete='cascade',
    )
    parent_path = fields.Char(index=True)
    child_ids = fields.One2many(
        comodel_name='hr.hospital.disease',
        inverse_name='parent_id',
        string='Підвиди',
    )
    complete_name = fields.Char(
        string='Повна назва',
        compute='_compute_complete_name',
        store=True,
        recursive=True,
    )

    @api.depends('complete_name')
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = rec.complete_name or rec.name

    @api.depends('name', 'parent_id.complete_name')
    def _compute_complete_name(self):
        for rec in self:
            rec.complete_name = (
                f'{rec.parent_id.complete_name} / {rec.name}'
                if rec.parent_id else rec.name
            )

    @api.constrains('parent_id')
    def _check_parent_recursion(self):
        if self._has_cycle():
            raise ValidationError(
                'Хвороба не може бути батьківською сама для себе!')

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        if self.env.context.get('active_model') == 'hr.hospital.doctor':
            res['doctor_ids'] = [(6, 0, self.env.context.get('active_ids', []))]
        return res
