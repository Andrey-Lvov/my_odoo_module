from odoo import fields, models


class HrHospitalDoctor(models.Model):
    _name = 'hr.hospital.doctor'
    _description = 'Doctor'

    name = fields.Char(required=True)
    mentor_id = fields.Many2one('hr.hospital.doctor', string='Лікар, що спостерігає')