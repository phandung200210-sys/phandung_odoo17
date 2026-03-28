from odoo import models, fields

class SchoolStudentInherit(models.Model):
    _inherit = 'school.student'

    email = fields.Char(string="Email")
    phone = fields.Char(string="Số điện thoại")
    address = fields.Char(string="Địa chỉ")