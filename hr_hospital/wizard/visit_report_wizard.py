from odoo import api, fields, models


class VisitReportWizard(models.TransientModel):
    _name = 'visit.report.wizard'
    _description = 'Звіт по візитах'

    doctor_ids = fields.Many2many(
        comodel_name='hr.hospital.doctor', string='Лікарі')
    patient_ids = fields.Many2many(
        comodel_name='hr.hospital.patient', string='Пацієнти')
    date_from = fields.Date(string='Початок періоду')
    date_to = fields.Date(string='Кінець періоду')
    only_done = fields.Boolean(string='Лише завершені візити')
    disease_id = fields.Many2one(
        comodel_name='hr.hospital.disease', string='Хвороба')

    def action_report(self):
        self.ensure_one()
        domain = []
        if self.doctor_ids:
            domain.append(('doctor_id', 'in', self.doctor_ids.ids))
        if self.patient_ids:
            domain.append(('patient_id', 'in', self.patient_ids.ids))
        if self.date_from:
            domain.append(('planned_datetime', '>=', self.date_from))
        if self.date_to:
            domain.append(('planned_datetime', '<=',
                           f'{self.date_to} 23:59:59'))
        if self.only_done:
            domain.append(('state', '=', 'done'))
        if self.disease_id:
            domain.append(('disease_id', 'child_of', self.disease_id.id))
        return {
            'type': 'ir.actions.act_window',
            'name': 'Звіт по візитах',
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': domain,
            'target': 'main',
        }

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        model = self.env.context.get('active_model')
        ids = self.env.context.get('active_ids') or []
        if model == 'hr.hospital.doctor':
            res['doctor_ids'] = [(6, 0, ids)]
        elif model == 'hr.hospital.patient':
            res['patient_ids'] = [(6, 0, ids)]
        return res