from odoo import models, fields


class SchoolStudent(models.Model):
    _inherit = 'school.student'

    teacher_id = fields.Many2one(
        'school.teacher',
        string="Giáo viên"
    )