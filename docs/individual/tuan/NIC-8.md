# Tuấn · Đặc tả năm thao tác của người thiết kế

[Sprint 3 · NIC-8](https://fitngthz.atlassian.net/jira/browse/NIC-8) · Hạn 29/12/2026 · Báo cáo cá nhân

**Tài liệu đã rà soát:** [Use Case](../../SRS/diagrams/UC-02.svg) và [đặc tả STD-MF-02](../../SRS/STD-MF-02.md).

**Trả lời hai câu hỏi báo cáo:**
- **Vì sao chọn vai trò mẫu là một bước xem trước?** Trong luồng `STD-MF-02`, chỉ có **Người thiết kế** trực tiếp thao tác trên hệ thống. Vai trò mẫu (`R1`, `R2`) chỉ là lựa chọn đầu vào ở bước `UC-04` để người thiết kế thử xem màn hình hiển thị ra sao và kiểm tra máy chủ có lọc bỏ Email với `R2` chưa. Vai trò mẫu không tự đăng nhập hay làm việc độc lập nên không vẽ thành tác nhân riêng.
- **Người duyệt can thiệp ở luồng nào?** Người duyệt không tham gia trong `STD-MF-02` mà chỉ làm việc ở luồng **`STD-MF-04`** (duyệt và công bố cấu hình). Trong `STD-MF-02`, người thiết kế chỉ dừng ở bước lưu bản nháp kèm mô tả tác động nên màn hình đang chạy của nhân viên chưa bị ảnh hưởng. *(Việc tạo thêm trường mới thuộc `STD-MF-01`.)*

| Nội dung | Thành viên tự bổ sung |
|---|---|
| Phần đã sửa và lý do | Cập nhật [STD-MF-02.md](../../SRS/STD-MF-02.md) để ghi rõ tiền điều kiện, luồng chính, ngoại lệ và kết quả kiểm tra được cho cả 5 thao tác `UC-01`–`UC-05`, giữ ví dụ chung `M1`/`M2`/`R1`/`R2`, phân biệt rõ lưu nháp với duyệt/công bố và bổ sung lưu ý không ghi đè cấu hình gốc khi lưu sau bước xem `R2` (`TC-14`). Cập nhật [UC-02.drawio](../../SRS/diagrams/UC-02.drawio) và xuất lại [UC-02.svg](../../SRS/diagrams/UC-02.svg) theo nền trắng, chữ đen đúng quy định của nhóm, có thêm 3 ghi chú ngắn về kiểm tra máy chủ, vai trò mẫu và ranh giới `STD-MF-04`. |
| Cách đối chiếu với đề bài và sơ đồ liên quan | Đối chiếu yêu cầu `STD-FR-02`, `STD-RQ-CORE-02`, `STD-AC-02` trong `Studio/REQUIREMENTS.md`. Rà khớp mã `UC-01`–`UC-05` và màn hình `UI-01`–`UI-04` với [Traceability](../../SRS/Traceability.md), [ACT-02](../../SRS/diagrams/ACT-02.svg), [FLOW-02](../../SRS/diagrams/FLOW-02.svg); khớp tên lớp/trường (`LayoutDraft`, `base_revision`, `version`, `request_key`) với [Data Dictionary](../../SWD/Data-Dictionary.md), [API Contract](../../SWD/API-Contract.md) và dùng chung 18 ca `TC-01`–`TC-18` trong [ma trận kiểm thử](../../testing/README.md). |
| Kết quả kiểm tra, hạn chế còn lại | Đã mở kiểm tra `UC-02.drawio` trên diagrams.net và mở `UC-02.svg` trên trình duyệt: ảnh hiện rõ, đúng dấu tiếng Việt, không bị tràn chữ và khớp nội dung với bản nguồn. Các đường dẫn trong `STD-MF-02.md` đều bấm mở đúng tệp. Hạn chế hiện tại là nhóm chưa cài add-on `erp_studio_student` nên 18 ca kiểm thử chưa chạy thực tế và 6 mục `G0-1`–`G0-6` trong [Fit-Gap](../../SRS/Fit-Gap.md) vẫn đang chờ chốt. |
| Liên kết PR, phiên bản và phản hồi của người rà soát | Nhánh làm việc: `docs/tuan/NIC-8-use-case` (từ fork cá nhân). Link PR: sẽ dán vào ngay sau khi tạo PR gửi về `main` của nhóm. Người rà soát: Thái (chưa có nhận xét). |
| Việc tiếp theo và người cần phối hợp | Nhờ Thanh (`NIC-9`) xem lại lần cuối mã `UC`/`UI` và chốt `G0-4`; phối hợp Trung (`NIC-10`) kiểm tra `G0-2` trên `res.partner` và cùng Thịnh (`NIC-11`) chốt `G0-5` về lưu nháp kèm `BLOCK_APPROVAL` và `request_key`; gửi PR vào Jira `NIC-8` để Thái (`NIC-12`) góp ý và duyệt. |

[Quay lại danh sách nhóm](../README.md)
