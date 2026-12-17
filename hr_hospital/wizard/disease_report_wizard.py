from datetime import date, datetime, time
from dateutil.relativedelta import relativedelta
from odoo import api, fields, models
from odoo.exceptions import UserError


class DiseaseReportWizard(models.TransientModel):
    _name = 'disease.report.wizard'
    _description = 'Звіт по хворобах за місяць'

    doctor_ids = fields.Many2many('hr.hospital.doctor', string='Лікарі')
    disease_ids = fields.Many2many('hr.hospital.disease', string='Хвороби')
    date_from = fields.Date(string='З', required=True,
                            default=lambda self: date.today().replace(day=1))
    date_to = fields.Date(string='По', required=True,
                          default=lambda self: date.today().replace(day=1)
                          + relativedelta(months=1, days=-1))

    def action_report(self):
        self.ensure_one()
        if self.date_from > self.date_to:
            raise UserError('Дата «з» не може бути пізніше дати «по».')
        domain = [
            ('planned_datetime', '>=', datetime.combine(self.date_from, time.min)),
            ('planned_datetime', '<=', datetime.combine(self.date_to, time.max)),
        ]
        if self.doctor_ids:
            domain.append(('doctor_id', 'in', self.doctor_ids.ids))
        if self.disease_ids:
            domain.append(('disease_id', 'in', self.disease_ids.ids))
        return {
            'type': 'ir.actions.act_window',
            'name': 'Звіт по хворобах',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,pivot,graph,form',
            'domain': domain,
            'context': {'group_by': 'disease_id'},
            'target': 'main',
        }