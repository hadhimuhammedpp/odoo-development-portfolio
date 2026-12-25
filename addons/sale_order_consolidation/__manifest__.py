# -*- coding: utf-8 -*-
{
    'name': 'Sale Order Consolidation',
    'version': '20.0.0.0.0',
    'depends': ['base','sale'],
    'sequence': 0,
    'installable': True,
    'application': True,
    'data': [
             'wizard/dominating_quotation_view.xml',
             'security/ir.access.csv',
             'views/sale_order_views.xml'
    ]
}