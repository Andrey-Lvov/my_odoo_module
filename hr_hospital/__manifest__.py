{
    'name': 'HR Hospital',
    #'summary': '',
    'author': 'Odoo School',
    'website': 'https://odoo.school/',
    'category': 'Customizations',
    'license': 'OPL-1',
    'version': '19.0.1.0.0',

    'depends': [
        'base',
        'mail'
    ],

    'external_dependencies': {
        'python': [],
    },

    'data': [
        'security/ir.model.access.csv',
        'data/hr_hospital_disease_data.xml',
        'data/hospital_doctor_category_data.xml',
        'data/hr_hospital_visit_server_actions.xml',
        # views
        'views/hr_hospital_doctor_views.xml',
        'views/hr_hospital_patient_views.xml',
        'views/hr_hospital_disease_views.xml',
        'views/hr_hospital_visit_views.xml',
        'views/hr_hospital_actions.xml',
        'views/hospital_doctor_category_views.xml',
        'views/hospital_doctor_history_views.xml',
        # reports
        'report/hr_hospital_doctor_report.xml',
        'report/hr_hospital_doctor_templates.xml',
        # +++ wizard
        'wizard/mass_reassign_doctor_wizard_views.xml',
        'wizard/visit_report_wizard_views.xml',
        'wizard/disease_report_wizard_views.xml',
        # ---- wizard
        'views/hr_hospital_menus.xml',

    ],

    'demo': [
        'demo/hr_hospital_doctor_demo.xml',
        'demo/hr_hospital_patient_demo.xml',
        'demo/hospital_doctor_history_demo.xml',
        'demo/hr_hospital_disease_demo.xml',
        'demo/hr_hospital_visit_demo.xml',
    ],

    'installable': True,
    'auto_install': False,

    'images': [
        'static/description/icon.png'
    ],

}