{
    'name': 'School Management',
    'version': '1.0',
    'summary': 'Quản lý học sinh và môn học',
    'category': 'Education',
    'author': 'Admin',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_view.xml',
        'views/student_inherit_view.xml',
        'views/student_change_position.xml',
        'data/student_sequence.xml',
    ],
    'installable': True,
    'application': True,
}