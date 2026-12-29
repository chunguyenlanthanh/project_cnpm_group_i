# Studio Lab · Xem trước biểu mẫu Liên hệ

[Mở Studio Lab trên máy đã cài Odoo](http://localhost:8069/odoo/studio-mf02-lab) hoặc chọn **Studio Lab → Xem trước Liên hệ** trong menu ứng dụng. Nếu chưa thấy menu sau khi cài, tải lại trang Odoo.

Bản thử minh họa bước xem trước của STD-MF-02. Màn hình chỉ đọc hai liên hệ giả trong ứng dụng Liên hệ. Đổi lựa chọn không ghi dữ liệu, không sửa bố cục gốc và không tạo bản nháp. Các quy tắc hiển thị dùng cho bản thử vẫn cần nhóm thống nhất tại G0.

## Thử trong một phút

1. Dùng tài khoản **Thiết kế**. Chọn **R1 · Theo quyền tài khoản** và **M1 · Doanh nghiệp**. Kiểm tra ba dòng Tên, Điện thoại và Email.
2. Giữ M1 và chuyển sang **R2 · Hạn chế**. Dòng Email biến mất vì máy chủ đã loại cả nhãn và giá trị.
3. Giữ R2 và chuyển sang **M2 · Cá nhân**. Lúc này chỉ còn Tên. M2 vẫn có số điện thoại giả trong Liên hệ, nhưng điều kiện `is_company = true` chỉ cho phép hiện số điện thoại của doanh nghiệp.
4. Chuyển lại R1. Email xuất hiện bên dưới Tên. Điện thoại vẫn ẩn.

## Đối chiếu quyền

**Tài khoản** xác định quyền tối đa của người đăng nhập. **Vai trò mẫu** là lựa chọn trong màn hình xem trước. Chuyển sang R1 không cấp thêm quyền cho tài khoản Giới hạn.

| Tài khoản thử | Vai trò mẫu | M1 · Công ty Mẫu | M2 · Cá nhân Mẫu |
| --- | --- | --- | --- |
| Thiết kế | R1 | Tên, Điện thoại, Email | Tên, Email |
| Thiết kế | R2 | Tên, Điện thoại | Tên |
| Giới hạn | R1 hoặc R2 | Tên, Điện thoại | Tên |
| Nhân viên | Không có menu Studio Lab | Từ chối xem trước | Từ chối xem trước |

Dùng cửa sổ riêng tư để thử từng tài khoản mà vẫn giữ phiên quản trị ở cửa sổ chính. Đăng xuất giữa hai lần thử. Nếu Odoo hỏi tên cơ sở dữ liệu, chọn `project_cnpm_group_i`. Chỉ chụp phần kết quả, không chụp thông tin đăng nhập. Tài khoản quản trị dùng được để xem minh họa nhưng không thay cho tài khoản thử khi kiểm tra quyền.

Quy tắc ẩn Email chỉ có hiệu lực trong Studio Lab. Ứng dụng Liên hệ vẫn áp dụng quyền gốc của Odoo. Giữ nguyên hai bản ghi mẫu có mã `STUDIO-M1` và `STUDIO-M2`, không thay bằng dữ liệu thật. Khi không còn dùng, quản trị viên có thể vào **Cài đặt → Người dùng và công ty → Người dùng** và lưu trữ ba tài khoản có hậu tố **· Studio Lab**.

## Kiểm tra lại trên máy chủ

Trên máy đã cài, mở Docker Desktop. Nếu hai container đã dừng, chạy `docker start odoo-lab-db-1 odoo-lab-web-1` trong PowerShell. Trang localhost chỉ mở được trên máy này.

Lệnh sau chạy [bài kiểm tra chỉ đọc](checks/preview.py) với quyền của từng tài khoản thử. Lệnh không đăng nhập bằng trình duyệt và không in mật khẩu.

```powershell
docker exec odoo-lab-web-1 sh -c 'export PGHOST="$HOST" PGPORT="$PORT" PGUSER="$USER" PGPASSWORD="$PASSWORD"; exec odoo shell -d project_cnpm_group_i --no-http --log-level=error < /mnt/extra-addons/lab_studio_mf02/checks/preview.py'
```

Kết quả mong đợi là 8 tổ hợp xem trước đúng và 1 trường hợp từ chối truy cập. Đây là bước kiểm tra môi trường. [18 ca kiểm thử chính thức](../../docs/testing/README.md) vẫn cần được chạy riêng khi có chức năng tương ứng trong `erp_studio_student`.
