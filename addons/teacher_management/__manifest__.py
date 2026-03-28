{
    'name': 'Teacher Management',
    'version': '1.0',
    'depends': ['school_management'],  # rất quan trọng
    'data': [
        'security/ir.model.access.csv',
        'views/teacher_view.xml',
        'views/student_view_inherit.xml',
    ],
    'installable': True,
    'application': True,
}