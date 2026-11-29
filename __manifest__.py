
{
    'name': 'Dwell - Holiday Home Management',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Short-Term Rental & DTCM Compliance System',
    'author': 'Supernova Team',
    'depends': ['base', 'web', 'mail'],

    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/rental_agreement_sequence.xml',
        'views/property_views.xml',
        'views/menus.xml',
        'views/booking.xml',
        'views/rental_agreement_views.xml',
        'views/permit_views.xml',
        'views/service_task_views.xml',
        'report/rental_agreement_report.xml',
        'views/login_templates.xml',
        'views/website_templates.xml',
    ],

    'assets': {
        'web.assets_backend': [
            'dwell_management/static/src/scss/dwell_theme.scss',
        ],
        'web.assets_frontend': [
            'dwell_management/static/src/scss/dwell_login.scss',
        ],
    },

    'installable': True,
    'application': True,
}
