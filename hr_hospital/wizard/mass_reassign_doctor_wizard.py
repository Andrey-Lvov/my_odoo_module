from odoo import fields, models


class MassReassignDoctorWizard(models.TransientModel):
    _name = 'mass.reassign.doctor.wizard'
    _description = 'Масове перевизначення лікаря'

    new_doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Новий лікар',
        required=True,
    )
    change_date = fields.Date(
        string='Дата зміни',
        default=fields.Date.context_today,
    )
    patient_ids = fields.Many2many(
        comodel_name='hr.hospital.patient',
        string='Пацієнти',
        default=lambda self: self.env.context.get('active_ids'),
    )

    def action_reassign(self):
        self.ensure_one()
        self.patient_ids.write({
            'personal_doctor_id': self.new_doctor_id.id,
        })
        return {'type': 'ir.actions.act_window_close'}