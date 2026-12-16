{
    'name': 'Продажи: Типография',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Учет заказов на печать (формат, тираж, срок, производство)',
    'author': 'Иванова Александра Сергеевна, КТ-31-25',
    'license': 'LGPL-3',
    'depends': ['sale_management'],
    'data': [
        'views/sale_order_views.xml',
        'reports/sale_order_report.xml',
    ],
    'installable': True,
}