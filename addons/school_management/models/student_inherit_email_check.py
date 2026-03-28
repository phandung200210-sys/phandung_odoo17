from odoo import models, api
from odoo.exceptions import ValidationError
import re


class SchoolStudentInherit(models.Model):
    _inherit = 'school.student'

    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email:
                pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
                if not re.match(pattern, rec.email):
                    raise ValidationError("Email không hợp lệ!")