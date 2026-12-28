# Thanh · Hoạt động và điều hướng biểu mẫu

[Sprint 3 · NIC-9](https://fitngthz.atlassian.net/jira/browse/NIC-9) · Hạn 29/12/2026 · [PR #1](https://github.com/fitnguyenthaiz/project_cnpm_group_i/pull/1) · [Phiên bản sơ đồ 8161909](https://github.com/chunguyenlanthanh/project_cnpm_group_i/commit/8161909f59aff4415ee991117785c2c1cc32c498)

## Từ chọn biểu mẫu đến lưu nháp

[ACT-02](../../SRS/diagrams/ACT-02.svg) tách năm bước của STD-MF-02 thành hai làn **Người thiết kế** và **Hệ thống**. [FLOW-02](../../SRS/diagrams/FLOW-02.svg) dùng ví dụ Liên hệ trong [đặc tả UC-01 đến UC-05](../../SRS/STD-MF-02.md) để minh họa từng nút và vị trí cảnh báo. Hai bước sắp xếp trường và đặt điều kiện cùng nằm ở UI-02.

1. Tại UI-01, chọn biểu mẫu Liên hệ và phiên bản nền V1, rồi bấm **Thiết kế**.
2. Tại UI-02, đưa Tên lên đầu nhóm, chọn thứ tự nhập và widget. Đặt điều kiện chỉ hiện Điện thoại khi `is_company = true`. Bấm **Xem trước**.
3. Tại UI-03, xem mẫu doanh nghiệp M1 với R1, sau đó đổi sang R2. Nếu người thiết kế có đủ quyền, R1 thấy Tên, Điện thoại và Email. R2 chỉ thấy Tên và Điện thoại. Với mẫu cá nhân M2, điều kiện hiển thị loại thêm Điện thoại.
4. Bấm **Tiếp tục** để đến UI-04. Nhập mô tả tác động và bấm **Lưu bản nháp**. Hệ thống lưu cấu hình từ UI-02, giữ nguyên biểu mẫu đang dùng. Giá trị mẫu và kết quả đã lọc ở UI-03 không được ghi vào nháp.

## Khi có lỗi hoặc cảnh báo

| Tình huống | Phản hồi và đường quay lại | Ca đối chiếu |
|---|---|---|
| Điều kiện sai kiểu hoặc trường nguồn không còn tồn tại | Dừng xem trước, chỉ ra điều kiện sai ở UI-02 và giữ phần hợp lệ. Chọn lại nguồn hoặc giá trị Boolean rồi bấm **Xem trước**. | TC-06, TC-07 |
| Đổi vai trò hoặc mẫu | Xóa kết quả cũ ngay. Máy chủ lọc lại theo cả quyền người gọi và vai trò mẫu. UI-03 bỏ phản hồi cũ đến muộn. Trường ngoài quyền không xuất hiện trong dữ liệu, nhãn hay cảnh báo. | TC-08 đến TC-10, TC-18 |
| Trường bắt buộc bị ẩn theo điều kiện và chưa có giá trị | Trên mẫu riêng, UI-03 cảnh báo **chặn duyệt**. Chọn **Sửa bố cục** để quay lại UI-02, bỏ điều kiện ẩn và xem lại. Cũng có thể tiếp tục sang UI-04 để lưu nháp kèm cảnh báo. Duyệt và công bố thuộc STD-MF-04. | TC-12 |
| Thiếu mô tả tác động hoặc xung đột phiên bản | UI-04 không ghi. Bổ sung mô tả nếu thiếu. Nếu bản nền hoặc nháp đã đổi, giữ phần đang sửa riêng, tải lại và đối chiếu trước khi thử lại. | TC-13, TC-15 |

## Kết quả rà soát ngày 28/12/2026

Đã đối chiếu STD-FR-02, STD-MF-02, STD-AC-02 và STD-RQ-CORE-02 với [hợp đồng xử lý](../../SWD/API-Contract.md), [Sequence xem trước](../../SWD/diagrams/SEQ-Preview.svg), [Sequence lưu nháp](../../SWD/diagrams/SEQ-Save.svg) và [ma trận kiểm thử](../../testing/README.md).

Đã xuất lại [nguồn ACT-02](../../SRS/diagrams/ACT-02.drawio) và [nguồn FLOW-02](../../SRS/diagrams/FLOW-02.drawio) bằng draw.io. Các nhãn tiếng Việt khớp với SVG. Đã kiểm tra tám đường đi trên ACT-02, gồm lưu thành công, lưu kèm cảnh báo, đổi vai trò, quay lại sửa, sửa lỗi cấu hình, thiếu quyền khi mở, mất quyền khi xem trước và từ chối ghi. Cả năm đường chuyển tiếp trên FLOW-02 đều nối đúng màn hình.

Các ca kiểm thử trên Odoo chưa chạy. Khi gửi PR, chưa có nhận xét của người duyệt. Cần cùng Tuấn và Thái xác nhận [G0-4](../../SRS/Fit-Gap.md) về widget, phép so sánh Boolean và thống nhất mẫu riêng cho TC-12.

[Quay lại danh sách nhóm](../README.md)
