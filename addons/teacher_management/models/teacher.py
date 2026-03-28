from odoo import models, fields


class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = 'Giáo viên'

    name = fields.Char(string="Tên giáo viên", required=True)

    subject_id = fields.Many2one(
        'school.subject',
        string="Môn học"
    )