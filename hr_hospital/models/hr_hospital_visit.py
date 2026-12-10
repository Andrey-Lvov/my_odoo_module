from odoo import api, fields, models
from odoo.exceptions import UserError


class HrHospitalVisit(models.Model):
    _name = 'hr.hospital.visit'
    _description = 'Patient Visit'

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
#    doctor_id = fields.Many2one('hr.hospital.doctor')
#    patient_id = fields.Many2one('hr.hospital.patient')
#    disease_id = fields.Many2one('hr.hospital.disease')
    doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Лікар',
    )
    patient_id = fields.Many2one(
        comodel_name='hr.hospital.patient',
        string='Пацієнт',
    )
    summary = fields.Html(string='Епікриз')
    disease_id = fields.Many2one(
        comodel_name='hr.hospital.disease',
        string='Хвороба',
    )
    state = fields.Selection(
        selection=[
            ('planned', 'Заплановано'),
            ('done', 'Завершено'),
            ('cancelled', 'Скасовано'),
        ],
        string='Статус візиту',
        default='planned',
        required=True,
    )
    planned_datetime = fields.Datetime(
        string='Запланована дата та час')
    visit_datetime = fields.Datetime(
        string='Дата та час візиту')

    _LOCKED_FIELDS = {'planned_datetime', 'visit_datetime', 'doctor_id'}

    def write(self, vals):
        done = self.filtered(lambda v: v.state == 'done')
        if done:
            if self._LOCKED_FIELDS & set(vals):
                raise UserError(
                    'Не можна змінювати дату, час або лікаря '
                    'візиту, що вже відбувся!')
            if vals.get('active') is False:
                raise UserError(
                    'Не можна архівувати візит, що вже відбувся!')
        return super().write(vals)

    @api.ondelete(at_uninstall=False)
    def _unlink_except_done(self):
        if any(v.state == 'done' for v in self):
            raise UserError(
                'Не можна видаляти візит, що вже відбувся!')
