from datetime import datetime

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class HrHospitalDoctor(models.Model):
    _name = 'hr.hospital.doctor'
    _description = 'Doctor'
    _inherit = ['hospital.medic.info']

    name = fields.Char(required=True)
    mentor_id = fields.Many2one('hr.hospital.doctor', string='Ментор')
    mentor_category_id = fields.Many2one(
        related='mentor_id.category_id', string='Категорія ментора')
    category_id = fields.Many2one(comodel_name='hospital.doctor.category', string='Категорія',)
    user_id = fields.Many2one(
        comodel_name='res.users',
        string='Користувач системи',
    )
    is_intern = fields.Boolean(
        string='Лікар є інтерном',
        compute='_compute_is_intern',
        store=True,
    )

    intern_ids = fields.One2many(
        'hr.hospital.doctor', 'mentor_id', string='Інтерни')

    visit_ids = fields.One2many(
        comodel_name='hr.hospital.visit',
        inverse_name='doctor_id',
        string='Візити',
    )
    patient_ids = fields.One2many(
        comodel_name='hr.hospital.patient',
        inverse_name='personal_doctor_id',
        string='Пацієнти',
    )

    @api.depends('category_id')
    def _compute_is_intern(self):
        intern = self.env.ref(
            'hr_hospital.doctor_category_intern',
            raise_if_not_found=False,
        )
        for rec in self:
            rec.is_intern = bool(intern) and rec.category_id == intern

    @api.constrains('mentor_id')
    def _check_mentor(self):
        for rec in self:
            if rec.mentor_id.is_intern:
                raise ValidationError(
                    'Інтерн не може бути ментором!')
            if rec.mentor_id == rec:
                raise ValidationError(
                    'Лікар не може бути ментором сам собі!')


    @api.depends('mentor_id')
    def _compute_is_intern(self):
        """Ознаку «інтерн» обчислюємо за наявністю лікаря-ментора:
        лікар, у якого є ментор, вважається інтерном. Як альтернатива
        розглядалася ознака з категорії лікаря (hospital.doctor.category),
        але від цього варіанта відмовився, бо категорія описує спеціалізацію, а не статус
        навчання, і її легко забути змінити. Ментор же для інтерна
        обов'язковий за змістом, тож ознака завжди відповідає даним.
        """
        for rec in self:
            rec.is_intern = bool(rec.mentor_id)

    def _get_report_visits(self):
        """Візити лікаря для друкованого звіту, найновіші зверху.

        Беремо фактичну дату візиту, а якщо її ще немає, то заплановану.
        Візити без жодної дати йдуть у кінці.
        """
        self.ensure_one()
        return self.visit_ids.sorted(
            key=lambda v: (v.visit_datetime or v.planned_datetime
                           or datetime.min),
            reverse=True,
        )


    def action_quick_visit(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Запис до лікаря: %s' % self.name,
            'res_model': 'hr.hospital.visit',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_doctor_id': self.id},
        }