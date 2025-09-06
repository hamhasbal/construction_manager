{
    'name': 'Construction Manager',
    'version': '1.0',
    'summary': 'Manage construction projects, materials, labour, and profitability',
    'description': """
Construction Project Management
===============================
Features:
- Material planning
- Material requests & purchase orders
- Material tracking
- Labour tracking
- Profit & Loss reports
""",
    'author': 'Your Name',
    'website': 'http://www.yourcompany.com',
    'category': 'Project',
    'depends': ['base', 'purchase', 'stock', 'hr', 'project'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/menus.xml',
        'views/construction_project_views.xml',
        'views/material_plan_views.xml',
        'views/material_request_views.xml',
        'views/labour_views.xml',
        'views/expense_views.xml',
        'report/report_views.xml',
        # 'data/demo_data.xml',   # optional
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
