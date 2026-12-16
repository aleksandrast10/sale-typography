from odoo import api, fields, models
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    print_product = fields.Selection(
        [
            ('business_card', 'Визитки'),
            ('leaflet', 'Листовки / Флаеры'),
            ('booklet', 'Буклеты'),
            ('catalog', 'Каталоги / Журналы'),
            ('book', 'Книги / Брошюры'),
            ('poster', 'Плакаты / Афиши'),
            ('banner', 'Баннеры / Растяжки'),
            ('sticker', 'Наклейки / Стикеры'),
            ('calendar', 'Календари'),
            ('notebook', 'Блокноты / Ежедневники'),
            ('folder', 'Папки / Конверты'),
        ],
        string='Тип продукции',
        default='leaflet',
    )

    print_format = fields.Selection(
        [
            ('a6', 'А6 (105х148 мм)'),
            ('a5', 'А5 (148х210 мм)'),
            ('a4', 'А4 (210х297 мм)'),
            ('a3', 'А3 (297х420 мм)'),
            ('a2', 'А2 (420х594 мм)'),
            ('a1', 'А1 (594х841 мм)'),
            ('euro', 'Евробуклет (210х100 мм)'),
            ('custom', 'Нестандартный размер'),
        ],
        string='Формат',
        default='a4',
    )

    total_print_run = fields.Integer(
        string='Общий тираж',
        compute='_compute_total_print_run',
        store=True,
        readonly=True,
        help='Суммарный тираж по строкам заказа. Редактируется в строках.',
    )

    print_deadline = fields.Date(string='Срок готовности')

    production_state = fields.Selection(
        [
            ('not_started', 'Не начато'),
            ('in_progress', 'В производстве'),
            ('done', 'Завершён'),
        ],
        string='Состояние производства',
        default='not_started',
        required=True,
        tracking=True,
    )

    is_late = fields.Boolean(string='Просрочен', compute='_compute_is_late', store=True)

    @api.depends('order_line.print_run')
    def _compute_total_print_run(self):
        for order in self:
            order.total_print_run = sum(order.order_line.mapped('print_run'))

    @api.depends('print_deadline', 'production_state')
    def _compute_is_late(self):
        today = fields.Date.today()
        for order in self:
            order.is_late = (
                order.production_state != 'done'
                and order.print_deadline
                and order.print_deadline < today
            )

    def action_start_production(self):
        self.write({'production_state': 'in_progress'})

    def action_finish_production(self):
        self.write({'production_state': 'done'})
    
    def write(self, vals):
        protected = {'print_product', 'print_format', 'print_run', 'print_deadline'}
        if protected & vals.keys():
            if any(order.production_state == 'done' for order in self):
                raise ValidationError('Нельзя менять параметры типографии у завершённого заказа')
        return super().write(vals)