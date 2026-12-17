from odoo import fields, models


class HrHospitalPatient(models.Model):
    _name = 'hr.hospital.patient'
    _description = 'Пацієнт'
    _inherit = ['hospital.medic.info']

    name = fields.Char(required=True)
    phone = fields.Char(string='Телефон')

    personal_doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Персональний лікар',
    )
    doctor_history_ids = fields.One2many(
        comodel_name='hospital.doctor.history',
        inverse_name='patient_id',
        string='Історія персональних лікарів',
    )
    insurance_number = fields.Char(
        string='Номер страхового поліса',
        size=20,
    )

    visit_count = fields.Integer(compute='_compute_visit_count')

    def _compute_visit_count(self):
        for rec in self:
            rec.visit_count = self.env['hr.hospital.visit'].search_count(
                [('patient_id', '=', rec.id)])

    def action_open_visits(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Візити: %s' % self.name,
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form,calendar',
            'domain': [('patient_id', '=', self.id)],
            'context': {'default_patient_id': self.id},
        }

    def action_quick_visit(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Новий запис до лікаря',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_patient_id': self.id,
                'default_doctor_id': self.personal_doctor_id.id,
                'default_name': 'Візит: %s' % self.name,
            },
        }