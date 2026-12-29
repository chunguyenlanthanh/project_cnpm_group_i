{
    'name': 'Studio Lab – Mẫu xem trước',
    'summary': 'Đối chiếu quyền xem trên hai liên hệ giả cho STD-MF-02',
    'version': '19.0.1.0.0',
    'category': 'Productivity',
    'author': 'Nhóm I CNPM',
    'license': 'LGPL-3',
    'depends': ['base', 'web', 'contacts'],
    'data': [
        'security/groups.xml',
        'data/samples.xml',
        'views/actions.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'lab_studio_mf02/static/src/preview.js',
            'lab_studio_mf02/static/src/preview.xml',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
