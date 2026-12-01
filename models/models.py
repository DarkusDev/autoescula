# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date
from dateutil.relativedelta import relativedelta

class autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las características de una autoescuela'

    name = fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Teléfono de contacto')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos')
    examen_ids = fields.Many2many('autoescuela.examen', 'autoescuela_autoescuela_examen_rel',
                                  'autoescuela_id', 'examen_id', string='Exámenes')

class profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las características de un profesor de autoescuela'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matrícula del coche')
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    incorporacion = fields.Date(string='Fecha de incorporación')
    antiguedad = fields.Integer(string='Antigüedad (años)', compute='_get_antiguedad')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos')
    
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

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor')
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Número de matrícula')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')
    
class examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las características de un examen de conducir realizado o pendiente de realizar'

    name = fields.Char("Código del Examen", default='Autogenerado', copy=False, readonly=True)
    fecha = fields.Date(string='Fecha del examen')
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', 'autoescuela_autoescuela_examen_rel',
                                       'examen_id', 'autoescuela_id', string='Autoescuelas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno', required=True)
    moneda_id = fields.Many2one('res.currency', string='Moneda',
                                default=lambda self: self.env.ref('base.EUR'))
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(string='Carnet', required=True,
                         help="AM = Ciclomotores (hasta 50 cc), "
                              "A1 = Motocicletas (potencia máxima 11 kW), "
                              "A2 = Motocicletas (potencia máxima 35 kW), "
                              "A = Motocicletas y triciclos de motor, "
                              "B = Automóviles (MMA hasta 3.500 kg)")
    aprobado = fields.Boolean(string='Aprobado')

