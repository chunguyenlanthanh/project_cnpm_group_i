"""Read-only check in Odoo shell, using the three local Studio Lab users."""
from lxml import etree
from odoo.exceptions import AccessError


def check_preview(env):
    model = env['lab.studio.mf02.preview']
    menu_id = env.ref('lab_studio_mf02.menu_preview').id
    form_id = env.ref('base.view_partner_form').id
    for profile in ('Thiết kế', 'Giới hạn', 'Nhân viên'):
        user = env['res.users'].search([('name', '=', profile + ' · Studio Lab')])
        assert len(user) == 1 and not user.share, f'Cần một tài khoản nội bộ đang hoạt động cho {profile}'
        lab = model.with_user(user).with_context(allowed_company_ids=[user.company_id.id])
        assert not lab.env.su and not lab.env.user.has_group('base.group_system')
        visible = menu_id in lab.env['ir.ui.menu']._visible_menu_ids()
        if profile == 'Nhân viên':
            assert not visible, 'Nhân viên vẫn thấy menu'
            try:
                lab.preview('R1', 'M1')
            except AccessError:
                print('OK | Nhân viên | Không có menu và bị từ chối xem trước')
            else:
                raise AssertionError('Nhân viên vẫn nhận được dữ liệu')
            continue

        assert visible, f'Thiếu menu cho {profile}'
        view = lab.env['res.partner'].get_view(view_id=form_id, view_type='form')
        fields = set(etree.fromstring(view['arch'].encode()).xpath('//field/@name'))
        assert {'name', 'phone', 'email', 'is_company'} <= fields
        for role in ('R1', 'R2'):
            for sample in ('M1', 'M2'):
                partner = lab.env.ref('lab_studio_mf02.partner_' + sample.lower())
                assert partner.is_company == (sample == 'M1')
                assert partner.name and partner.phone and partner.email
                expected = [{'label': 'Tên', 'value': partner.name}]
                if sample == 'M1':
                    expected.append({'label': 'Điện thoại', 'value': partner.phone})
                if profile == 'Thiết kế' and role == 'R1':
                    expected.append({'label': 'Email', 'value': partner.email})
                assert lab.preview(role, sample) == expected, (profile, role, sample)
                print('OK', profile, role, sample, ', '.join(row['label'] for row in expected), sep=' | ')
    print('Đạt 8 tổ hợp xem trước và 1 trường hợp từ chối truy cập.')


if not __debug__:
    raise RuntimeError('Cần bật kiểm tra assert trong Python.')
check_preview(env)
