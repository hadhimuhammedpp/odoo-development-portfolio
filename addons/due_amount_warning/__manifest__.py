# -*- coding: utf-8 -*-
{
    'name': 'Due Amount Warning',
    'version': '20.0.0.0.0',
    'depends': ['base','sale'],
    'sequence': 0,
    'installable': True,
    'application': True,
    'data': ['views/res_partner_view.xml',
             'views/sale_order_views.xml',
             'data/mail_template.xml'
    ]
}