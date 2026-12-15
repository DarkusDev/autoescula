# -*- coding: utf-8 -*-
{
      'name': "Autoescuela",

    'summary': "Gestión de autoescuelas, profesores, alumnos y exámenes",

    'description': """
Aplicación para gestionar autoescuelas: sus profesores, alumnos
y los exámenes de conducir realizados o pendientes de realizar.
    """,

    'author': "Nombre1 Apellido1, Nombre2 Apellido2, Nombre3 Apellido3",
    'website': "https://github.com/DarkusDev/autoescula",
    'category': 'Productivity',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_examen_view.xml',
        'views/autoescuela_menus.xml',
        'reports/autoescuela_alumno_report.xml',
        'reports/autoescuela_autoescuela_report.xml',
        'reports/autoescuela_examen_report.xml',
        'reports/autoescuela_profesor_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

