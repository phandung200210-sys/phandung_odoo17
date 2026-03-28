from odoo import models, api


class SchoolStudent(models.Model):
    _inherit = 'school.student'

    @api.model
    def create(self, vals):

        if not vals.get('student_code'):
            vals['student_code'] = self.env['ir.sequence'].next_by_code(
                'school.student'
            )

        return super().create(vals)