from odoo import fields, models


class HrHospitalVisit(models.Model):
    _name = 'hr.hospital.visit'
    _description = 'Patient Visit'

    name = fields.Char(required=True)
    doctor_id = fields.Many2one('hr.hospital.doctor')
    patient_id = fields.Many2one('hr.hospital.patient')
    disease_id = fields.Many2one('hr.hospital.disease')