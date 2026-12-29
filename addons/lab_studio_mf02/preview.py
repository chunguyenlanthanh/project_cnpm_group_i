"""Read-only demonstration of the MF-02 preview matrix using two lab contacts."""
from odoo import api, models
from odoo.exceptions import AccessError, ValidationError


class StudioLabPreview(models.AbstractModel):
    _name = 'lab.studio.mf02.preview'
    _description = 'Studio Lab – Đối chiếu vai trò mẫu'

    @api.model
    def preview(self, role, sample):
        # Restrict the public model method independently of the menu.
        user = self.env.user
        manager = user.has_group('base.group_system')
        if not user.has_group('base.group_user') or not (
            manager or user.has_group('lab_studio_mf02.group_preview')
        ):
            raise AccessError('Tài khoản chưa có quyền xem trước trong Studio Lab.')
        if role not in ('R1', 'R2') or sample not in ('M1', 'M2'):
            raise ValidationError('Lựa chọn mẫu không hợp lệ.')
        # Only the two fixture XML IDs are allowed. No arbitrary view or record ID.
        partner = self.env.ref('lab_studio_mf02.partner_' + sample.lower(), raise_if_not_found=False)
        if not partner or not partner.exists():
            raise ValidationError('Không tìm thấy dữ liệu mẫu.')
        partner.check_access('read')
        if partner.company_id != self.env.company or partner.ref != 'STUDIO-' + sample:
            raise AccessError('Mẫu nằm ngoài phạm vi thử nghiệm.')
        available = partner.fields_get(['name', 'phone', 'email', 'is_company'], attributes=['type'])
        result = []
        if 'name' in available:
            result.append({'label': 'Tên', 'value': partner.name or ''})
        if 'is_company' in available and 'phone' in available and partner.is_company:
            result.append({'label': 'Điện thoại', 'value': partner.phone or ''})
        if role == 'R1' and 'email' in available and (
            manager or user.has_group('lab_studio_mf02.group_preview_email')
        ):
            result.append({'label': 'Email', 'value': partner.email or ''})
        return result
