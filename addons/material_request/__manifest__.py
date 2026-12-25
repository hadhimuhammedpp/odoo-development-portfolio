# -*- coding: utf-8 -*-
{
    'name': 'material request',
    'version': '20.0.0.0.0',
    'depends': ['base','purchase'],
    'sequence': 0,
    'installable': True,
    'application': True,
    'data': [
             'security/groups.xml',
             'security/ir.access.csv',
             'views/mr_materials_views.xml',
             'views/mr_requests_views.xml',
             'views/mr_menus_views.xml',
             'data/sequence.xml',
             'views/mr_request_line.xml',

    ]
}