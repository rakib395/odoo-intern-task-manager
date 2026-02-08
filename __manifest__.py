# -*- coding: utf-8 -*-
# Part of Mehedi Hasan Rakib. See LICENSE file for full copyright and licensing details.
{

    'name':'Intern Task Manager',
    'version': '1.0',
    'summary':'Manage internal tasks assigned to employees or interns',
    'sequence': 2,
    'description':'A simple and easy module to track and manage intern tasks',
    'category':'Tasks',
    'author':'MindSynth',
    'website': 'https://xyz.com',
    'license': 'LGPL-3',
    
    'depends':['base', 'mail'],

    'data':['security/ir.model.access.csv',
        'views/intern_task_views.xml',
        'reports/report_pdf.xml',
    ],

    'demo': [],

    'installable': True,
    'application': True,
    'auto_install': False,
    



}