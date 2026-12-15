# -*- coding: utf-8 -*-

from datetime import date
from dateutil.relativedelta import relativedelta

from odoo import models, fields, api, _


class autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las características de una autoescuela'

    name = fields.Char(string='Nombre de la autoescuela', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    examen_ids = fields.Many2many('autoescuela.examen', string='Exámenes')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores asignados')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos matriculados')
    contacto = fields.Char(string='Contacto')


class profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las características de un profesor de autoescuela'

    name = fields.Char(string='Nombre del profesor', required=True)
    dni = fields.Char(string='DNI del profesor', required=True)
    coche = fields.Char(string='Coche del profesor')
    matricula = fields.Char(string='Matricula del coche')
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela asignada')
    incorporacion = fields.Date(string='Fecha de incorporación',
                                help='Fecha en la que el profesor se incorporó a la autoescuela')
    antiguedad = fields.Integer(string='Antigüedad', compute='_get_antiguedad',
                                help='Años que lleva el profesor en la autoescuela')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos del profesor')

    # Restricción SQL: no puede haber dos profesores con el mismo DNI
    _sql_constraints = [
        ('dni_profesor_unique', 'UNIQUE(dni)', 'Ya existe un profesor con ese DNI.'),
    ]

    @api.depends('incorporacion')
    def _get_antiguedad(self):
        hoy = date.today()
        for record in self:
            if record.incorporacion:
                record.antiguedad = relativedelta(hoy, record.incorporacion).years
            else:
                record.antiguedad = 0


class alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Permite definir las características de un alumno'

    name = fields.Char(string='Nombre del alumno', required=True)
    dni = fields.Char(string='DNI del alumno', required=True)
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor habitual')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')
    domicilio = fields.Char(string='Contacto')
    matricula = fields.Char(string='Número de matrícula')
    
    # Restricción SQL: no puede haber dos alumnos con el mismo número de matrícula
    _sql_constraints = [
        ('matricula_alumno_unique', 'UNIQUE(matricula)', 'Ya existe un alumno con ese número de matrícula.'),
    ]


class examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las características de un examen de conducir realizado o pendiente de realizar'

    # campo autoincrementado por una secuencia definida en 'data/autoescuela_sequence.xml'
    name = fields.Char("Código del Examen", default=lambda self: _('Autogenerado'),
                       copy=False, readonly=True, tracking=True)
    fecha = fields.Date(string='Fecha del Examen')
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas Asociadas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno a Examinar o Ya Examinado', required=True)
    moneda_id = fields.Many2one('res.currency', string="Moneda")
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(string='Tipo de Carnet', required=True,
                         help="AM = Ciclomotores (hasta 50 cc), \
A1 = Motocicletas (potencia máxima 11 kW), \
A2 = Motocicletas (potencia máxima 35 kW), \
A = Motocicletas y triciclos de motor, \
B = Automóviles (MMA hasta 3.500 kg)")
    aprobado = fields.Boolean(string='Aprobado')

    # se incluye la funcionalidad para generar la secuencia para el código de examen
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Autogenerado')) == _('Autogenerado'):
                vals['name'] = (self.env['ir.sequence'].
                                next_by_code('autoescuela.examen'))
        return super().create(vals_list)

    # texto personalizado que se muestra en el calendario
    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        for record in self:
            record.display_name = f"Código Examen: {record.name} - Carnet: {record.carnet}"