# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    additional_fsr_employee_ids = fields.Many2many(
        'hr.employee',
        'res_partner_additional_fsr_employee_rel',
        'partner_id',
        'employee_id',
        string='Additional FSR Employees',
        help='Additional Field Sales Representatives assigned to this contact.',
    )

    all_fsr_employee_ids = fields.Many2many(
        'hr.employee',
        string='All FSR Employees',
        compute='_compute_all_fsr_employee_ids',
        help='The primary FSR employee plus all additional FSR employees.',
    )

    fsr_employee_count = fields.Integer(
        string='FSR Count',
        compute='_compute_all_fsr_employee_ids',
    )

    @api.depends('fsr_employee_id', 'additional_fsr_employee_ids')
    def _compute_all_fsr_employee_ids(self):
        for partner in self:
            employees = partner.fsr_employee_id | partner.additional_fsr_employee_ids
            partner.all_fsr_employee_ids = employees
            partner.fsr_employee_count = len(employees)

    @api.onchange('fsr_employee_id', 'additional_fsr_employee_ids')
    def _onchange_fsr_employees_remove_duplicate(self):
        """Keep the primary FSR out of the additional FSR list."""
        if self.fsr_employee_id and self.fsr_employee_id in self.additional_fsr_employee_ids:
            self.additional_fsr_employee_ids = (
                self.additional_fsr_employee_ids - self.fsr_employee_id
            )

    @api.constrains('fsr_employee_id', 'additional_fsr_employee_ids')
    def _check_additional_fsr_employees(self):
        for partner in self:
            if partner.fsr_employee_id and partner.fsr_employee_id in partner.additional_fsr_employee_ids:
                raise ValidationError(_(
                    "The FSR Employee is already selected in Additional FSR "
                    "Employees. An employee can only appear once on a contact."
                ))

    @staticmethod
    def _strip_primary_from_additional_commands(vals):
        """Remove the primary FSR from the additional FSR commands.

        The FSR Employee Tracking module can set ``fsr_employee_id`` from the
        distribution route or the parent contact. If that employee is already
        in the additional list, appending an unlink command here keeps the two
        fields consistent before the constraint is validated.
        """
        if not vals.get('fsr_employee_id'):
            return vals
        commands = vals.get('additional_fsr_employee_ids')
        if not commands:
            commands = []
        else:
            commands = list(commands)
        commands.append((3, vals['fsr_employee_id']))
        vals['additional_fsr_employee_ids'] = commands
        return vals

    def _prepare_primary_fsr_for_create(self, vals):
        """Mirror the parent module's create-time route/parent FSR assignment."""
        if vals.get('fsr_employee_id'):
            return vals
        if vals.get('route_id'):
            route = self.env['distribution.route'].browse(vals['route_id'])
            if route.fsr_employee_id:
                vals['fsr_employee_id'] = route.fsr_employee_id.id
                return vals
        if vals.get('parent_id'):
            parent = self.env['res.partner'].browse(vals['parent_id'])
            if parent.fsr_employee_id:
                vals['fsr_employee_id'] = parent.fsr_employee_id.id
        return vals

    def _prepare_primary_fsr_for_write(self, vals):
        """Mirror the parent module's write-time route FSR assignment."""
        if 'fsr_employee_id' in vals:
            return vals
        if vals.get('route_id'):
            route = self.env['distribution.route'].browse(vals['route_id'])
            if route.fsr_employee_id:
                vals['fsr_employee_id'] = route.fsr_employee_id.id
        return vals

    @api.model_create_multi
    def create(self, vals_list):
        cleaned_vals_list = []
        for vals in vals_list:
            vals = self._prepare_primary_fsr_for_create(dict(vals))
            vals = self._strip_primary_from_additional_commands(vals)
            cleaned_vals_list.append(vals)
        return super().create(cleaned_vals_list)

    def write(self, vals):
        vals = self._prepare_primary_fsr_for_write(dict(vals))
        vals = self._strip_primary_from_additional_commands(vals)
        return super().write(vals)
