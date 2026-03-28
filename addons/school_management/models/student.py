from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Thông tin học sinh'

    name = fields.Char(string='Tên học sinh', required=True)
    birthday = fields.Date(string='Ngày sinh')
    student_code = fields.Char(string='Mã học sinh')

    subject_ids = fields.Many2many(
        'school.subject',
        string='Môn học đăng ký'
    )

    @api.constrains('student_code')
    def _check_student_code(self):
        for rec in self:
            if rec.student_code:
                exist = self.search([
                    ('student_code', '=', rec.student_code),
                    ('id', '!=', rec.id)
                ])
                if exist:
                    raise ValidationError("Mã học sinh đã tồn tại!")

class SchoolSubject(models.Model):
    _name = 'school.subject'
    _description = 'Môn học'

    name = fields.Char(string='Tên môn học', required=True)
    code = fields.Char(string='Mã môn')