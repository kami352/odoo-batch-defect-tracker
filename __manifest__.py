{
    'name': 'Batch Defect Tracker',
    'version': '1.0',
    'summary': 'Track production defects in real-time',
    'description': """
        Track defects during production with machine/operator correlation,
        real-time trends, and batch-level defect analysis.
    """,
    'author': 'Your Name',
    'website': 'https://www.yourcompany.com',
    'category': 'Manufacturing',
    'depends': ['stock', 'maintenance'],  # Added maintenance module dependency
    'data': [
        'security/ir.model.access.csv',
        'views/batch_defect_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}