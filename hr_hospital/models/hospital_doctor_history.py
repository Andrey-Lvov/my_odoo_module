from odoo import api, fields, models

class HospitalDoctorHistory(models.Model):
    _name = 'hospital.doctor.history'
    _description = 'Історія персональних лікарів'
    _order = 'appointment_date desc'

    patient_id = fields.Many2one(
        comodel_name='hr.hospital.patient',
        string='Пацієнт',
        required=True,
        ondelete='cascade',
    )
    doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Лікар',
        required=True,
    )
    appointment_date = fields.Date(
        string='Дата призначення',
        required=True,
        default=fields.Date.context_today,
    )
    change_date = fields.Date(string='Дата заміни')
    active = fields.Boolean(default=True)


    @api.onchange('appointment_date', 'change_date')
    def _onchange_dates(self):
        if (self.appointment_date and self.change_date
                and self.change_date < self.appointment_date):
            return {
                'warning': {
                    'title': self.env._('Увага!'),
                    'message': self.env._('Дата зміни лікаря не може бути '
                                          'раніше ніж дата призначення'),
                },
            }
        return {}


    @api.depends(
        'patient_id.display_name',
        'doctor_id.display_name',
        'doctor_id.category_id.name',
        'appointment_date',
    )

    def _compute_display_name(self):
        for rec in self:
            category = rec.doctor_id.category_id.name
            category_part = f' ({category})' if category else ''
            date_part = (
                fields.Date.to_string(rec.appointment_date)
                if rec.appointment_date else ''
            )
            rec.display_name = (
                f'{rec.patient_id.display_name or ""} - '
                f'{rec.doctor_id.display_name or ""}'
                f'{category_part} {date_part}'
            ).strip()