from odoo import fields, models

class HospitalDoctorCategory(models.Model):
    _name = 'hospital.doctor.category'
    _description = 'Кваліфікація лікаря'
    _order = 'sequence, name'

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)
    doctor_ids = fields.One2many(
        comodel_name='hr.hospital.doctor',
        inverse_name='category_id',
        string='Лікарі',
    )

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        'Кваліфікація з такою назвою вже існує!',
    )