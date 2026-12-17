from odoo import api, fields, models
from odoo.exceptions import UserError


class HrHospitalVisit(models.Model):
    _name = 'hr.hospital.visit'
    _description = 'Patient Visit'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
#    doctor_id = fields.Many2one('hr.hospital.doctor')
#    patient_id = fields.Many2one('hr.hospital.patient')
#    disease_id = fields.Many2one('hr.hospital.disease')
    doctor_id = fields.Many2one(
        comodel_name='hr.hospital.doctor',
        string='Лікар',
        tracking=True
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
        tracking=True
    )
    planned_datetime = fields.Datetime(
        string='Запланована дата та час')
    visit_datetime = fields.Datetime(
        string='Дата та час візиту')

    same_disease_visit_count = fields.Integer(
        string='Візити з цією хворобою',
        compute='_compute_same_disease_visit_count',
    )

    def _compute_same_disease_visit_count(self):
        for rec in self:
            rec.same_disease_visit_count = self.search_count(
                [('disease_id', '=', rec.disease_id.id)]
            ) if rec.disease_id else 0

    def action_open_same_disease_visits(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Візити: %s' % self.disease_id.display_name,
            'res_model': 'hr.hospital.visit',
            'view_mode': 'list,form',
            'domain': [('disease_id', '=', self.disease_id.id)],
            'context': {'default_disease_id': self.disease_id.id},
        }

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

    @api.model
    def _cancel_overdue_visits(self, visits=None):
        domain = [
            ('state', '=', 'planned'),
            ('planned_datetime', '<', fields.Datetime.now()),
        ]
        overdue = visits.filtered_domain(domain) if visits else self.search(domain)
        overdue.write({'state': 'cancelled'})