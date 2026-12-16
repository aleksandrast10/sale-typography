from odoo import api, fields, models
from odoo.exceptions import ValidationError

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'
    print_run = fields.Integer(string='Тираж (экз.)', default=1)
    @api.constrains('print_run')
    def _check_print_run(self):
        for line in self:
            if line.print_run <= 0:
                raise ValidationError('Тираж строки должен быть больше нуля!')