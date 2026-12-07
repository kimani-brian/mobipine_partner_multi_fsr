# -*- coding: utf-8 -*-
{
    'name': "Contact Multiple FSR Employees",

    'summary': """Allow more than one FSR employee to be assigned to a contact""",

    'description': """
        Extends the FSR Employee Tracking module so that a contact/customer can
        be assigned more than one Field Sales Representative.

        The existing "FSR Employee" field remains the primary FSR and keeps
        driving sales orders, invoices, payments, reports and the mobile
        application. The new "Additional FSR Employees" field stores any extra
        FSRs assigned to the same contact.
    """,

    'author': 'Mobipine',
    'website': 'https://www.mobipine.com',
    'category': 'Sales/CRM',
    'version': '19.0.1.0.0',
    'depends': [
        'base',
        'hr',
        'mobipine_odoo_customer_fsr',
    ],
    'data': [
        'views/res_partner_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
