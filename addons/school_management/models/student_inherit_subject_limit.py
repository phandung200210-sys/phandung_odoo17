from odoo import models, api
from odoo.exceptions import ValidationError


class SchoolStudentInherit(models.Model):
    _inherit = 'school.student'

    @api.constrains('subject_ids')
    def _check_subject_limit(self):
        for rec in self:
            if len(rec.subject_ids) > 5:
                raise ValidationError(
                    "Một học sinh chỉ được đăng ký tối đa 5 môn học!"
                )