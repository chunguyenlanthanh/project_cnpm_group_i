# Phạm vi tùy biến Odoo · STD-MF-02

**Đề xuất cho G0** · Dùng cùng [Fit–Gap](../SRS/Fit-Gap.md) và [hợp đồng xử lý](API-Contract.md). Tham chiếu `Odoo/Odoo/Studio/CUSTOMIZATION.md` mục 1–3 và `CUSTOMIZATION_GUIDE.md` mục 1. Chưa có add-on được cài đặt để nghiệm thu.

| Nội dung | Phương án và giới hạn |
|---|---|
| Add-on | `erp_studio_student` trên Odoo 19 Community, phụ thuộc dự kiến `base`, `web`. Thống nhất đường dẫn `custom_addons/erp_studio_student` và cách gắn vào Docker trước khi tạo mã. |
| Dữ liệu nền | Đọc mô tả `res.partner` và `base.view_partner_form` đã đối chiếu. Xác minh thêm các phần kế thừa dưới quyền người dùng thường. Chưa cần ghi đè phương thức hay ghi vào view gốc. |
| Phần nhóm phát triển | Công cụ sắp xếp trường, kiểm tra điều kiện giới hạn, bản xem trước theo quyền và kho nháp riêng. Đối chiếu [từ điển dữ liệu](Data-Dictionary.md) trước khi viết model. |
| Quyền | Đề xuất nhóm người thiết kế riêng. Áp quyền thao tác theo model và quy tắc bản ghi theo chủ sở hữu, công ty. Không cấp quyền ghi mở rộng lên các model Odoo có sẵn. Kiểm tra lại khi gọi trực tiếp. |
| Nhập liệu | Cho phép trường, kiểu, toán tử và widget đã xác nhận. Từ chối mã, biểu thức tùy ý hoặc tham chiếu đã mất. Dùng thông báo đủ để sửa lỗi nhưng không tiết lộ dữ liệu cấm. |
| Ghi dữ liệu | Ghi trong một giao dịch, đối chiếu phiên bản nền và bản nháp. Chốt lịch sử khóa yêu cầu để chống ghi trùng. Lưu người thực hiện và thời điểm, tránh lưu dữ liệu mẫu nhạy cảm. |
| Dừng và khôi phục | Tạm ngưng thao tác mới bằng quyền hoặc cấu hình. Giữ dữ liệu nháp để đối chiếu. Sao lưu trước khi nâng cấp và thử khôi phục trên môi trường riêng. |
| Ngoài phạm vi tuần này | Tạo trường mới, duyệt, công bố, khôi phục cấu hình, thu câu trả lời khảo sát và các luồng AI. |

## Đối chiếu hồ sơ môn học

- Phần thiết kế hiện có gồm tài liệu này, [hợp đồng xử lý](API-Contract.md), [bảng kiểm thử](../testing/README.md) và [hướng dẫn Docker](Runbook.md). Các tệp còn ở bước thiết kế.
- Trước khi thử cài add-on, kiểm tra manifest, các tệp khởi tạo, thứ tự nhóm quyền → ACL → quy tắc bản ghi → view, danh sách dữ liệu giả và ca cài đặt/nâng cấp. Ghi lại quyền của tài khoản thường khi kiểm thử.
- [Phạm vi đã xác nhận](../meetings/README.md) bao gồm STD-MF-06 và STD-MF-07. Theo mục 8 của `AI_REQUIREMENTS_STANDARD.md`, nhóm cần lập thẻ mô hình cho hai nhiệm vụ, quy trình thực nghiệm, mô tả và danh mục dữ liệu, mã huấn luyện/đánh giá/phục vụ, danh mục sản phẩm kèm giá trị kiểm tra và báo cáo đánh giá. Các đầu ra đó chưa nằm trong hồ sơ STD-MF-02 này.
