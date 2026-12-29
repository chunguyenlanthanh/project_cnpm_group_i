# Đối chiếu báo cáo mẫu với STD-MF-02

Sprint 3 tập trung vào **thiết kế bố cục biểu mẫu và xem trước**. Khi đọc sơ đồ, hãy theo dõi hai câu hỏi. Vai trò bị hạn chế có nhận được dữ liệu được bảo vệ không? Sau khi xem trước và lưu nháp, người đang sử dụng biểu mẫu có thấy màn hình cũ bị thay đổi không?

## 1. Căn cứ từ đề bài Studio

Tài liệu môn học `Odoo/Odoo/Studio/REQUIREMENTS.md`, mục 3, 5, 6 và 12, xác định các yêu cầu sau.

| Mã | Điều cần thể hiện trên sơ đồ và trong ca kiểm tra |
| --- | --- |
| STD-FR-02 và STD-MF-02 | Người thiết kế chọn màn hình và phiên bản nền, sắp xếp trường và nhóm, đặt điều kiện hiển thị, xem trước theo vai trò rồi lưu bố cục kèm mô tả tác động. Màn hình đang dùng vẫn giữ nguyên. |
| STD-AC-02 | Máy chủ kiểm tra quyền. Dữ liệu bị giới hạn phải được loại khỏi kết quả trả về cho vai trò xem trước. |
| STD-MF-02, nhánh ngoại lệ | Nếu một trường bắt buộc bị ẩn và chưa có giá trị, hệ thống cảnh báo và chặn duyệt. Việc duyệt và công bố thuộc STD-MF-04. |
| STD-RQ-CORE-02 | Kiểm tra kiểu của trường dùng trong điều kiện, từ chối mã tùy ý và phát hiện tham chiếu tới trường đã bị xóa trước khi công bố. |

Giảng viên đã xác nhận [phạm vi toàn dự án](../README.md) gồm năm luồng nghiệp vụ và hai luồng AI theo mục 1, 6 và 13 của đề bài. Bảng trên đối chiếu riêng STD-MF-02 cho Sprint 3.

## 2. Các mục tham khảo từ PDCMS

Tệp mẫu của nhóm khác là **Copy of Final_Project_Report_PDCMS.docx.pdf** (419 trang). Bảng dưới dùng số trang của trình đọc PDF, tính bìa là trang 1. Ví dụ, PDF trang 26 có số 25 ở chân trang. Mục lục ở trang 2–5 có một số chỗ lệch nên bảng dùng trang thực tế của từng nội dung. Các mục này giúp nhóm chọn cách trình bày, chưa đủ để xác định yêu cầu nộp bài của môn học.

| Phần trong mẫu | Trang PDF | Cách áp dụng cho nhóm |
| --- | --- | --- |
| I–II. Giới thiệu và quản lý dự án | 8–22 | Ghi phạm vi, phân công, rủi ro và cách xét duyệt thay đổi trong [kế hoạch dự án](../PMP/README.md). |
| III.1–2. Bối cảnh, tác nhân, ca sử dụng | 23–34 | [Sơ đồ ngữ cảnh](../SRS/diagrams/CTX-02.svg) xác định ranh giới hệ thống. [Use Case](../SRS/diagrams/UC-02.svg) thể hiện mục tiêu của người thiết kế. Đọc kèm [đặc tả](../SRS/STD-MF-02.md). |
| III.3.1–3.2. Luồng màn hình, quyền và bố cục | 35, 39, 43, 47, 50–52, 55 | Dùng [luồng màn hình](../SRS/diagrams/FLOW-02.svg) để chỉ ra cách chuyển giữa chỉnh sửa và xem trước, kể cả khi đổi vai trò mẫu. |
| III.3.1.11 và IV.2. ERD và thiết kế cơ sở dữ liệu | 54, 151 | [ERD](../SWD/diagrams/ERD-02.svg) thể hiện quan hệ giữa dữ liệu bố cục và các đối tượng Odoo. Phân biệt mô hình đề xuất với bảng đã có trong cơ sở dữ liệu. |
| IV.1. Kiến trúc và sơ đồ gói | 139–143, 146 | Mô tả [kiến trúc Odoo](../SWD/README.md) và [các gói của add-on](../SWD/diagrams/PKG-02.svg). |
| IV.3. Thiết kế chi tiết theo chức năng | 152–156 | Đối chiếu [các lớp](../SWD/diagrams/CLASS-02.svg) với hai sơ đồ tuần tự [xem trước](../SWD/diagrams/SEQ-Preview.svg) và [lưu nháp](../SWD/diagrams/SEQ-Save.svg). Xác định bước nào đọc và bước nào ghi dữ liệu. |
| V–VI. Kiểm thử, bàn giao và hướng dẫn | 314–318, 319–321, 339 | Soạn [ca kiểm tra](../testing/README.md) và [hướng dẫn vận hành](../SWD/Runbook.md). Chỉ ghi kết quả đã chạy khi có bằng chứng. |

## 3. Cách tổ chức tệp tham khảo từ nhóm Sign

Ngày 27/12/2026, nhánh main của [kho tham khảo](https://github.com/dinhthanh413-sys/project_management_plan_cnpm_2026/tree/main/docs) có các thư mục PMP, SRS, SWD, individual, meetings, reports và testing. Các hồ sơ yêu cầu SIG-UR và khảo sát Fit-Gap nằm trong SRS. Nhóm đó lưu nguồn draw.io cùng ảnh xuất trong diagrams, ảnh kiểm chứng trong images và biên bản theo mã việc trong meetings. Một số thư mục mới có README.

Nhóm I dùng cùng cách chia thư mục, giữ mã STD của môn học và bổ sung thư mục sơ đồ thiết kế dưới SWD. Bản nháp hiện có một đặc tả cho STD-MF-02. Các quy tắc ký tài liệu, kết quả thử nghiệm và lịch họp của nhóm Sign không áp dụng cho Studio.

## 4. Phần nhóm bổ sung cho Sprint 3

- **Sơ đồ hoạt động** [ACT-02](../SRS/diagrams/ACT-02.svg) mô tả nhánh xử lý khi quyền bị giới hạn hoặc trường bắt buộc bị ẩn. Mẫu có sơ đồ luồng màn hình nhưng không có mục riêng cho sơ đồ hoạt động.
- **Đối chiếu với Odoo Community** trong [Fit-Gap](../SRS/Fit-Gap.md) để xác định phần có thể dùng lại, phần phải phát triển và những giả định cần kiểm chứng.
- **Theo dõi tiến độ** qua [báo cáo nhóm](../reports/) và [minh chứng cá nhân](../individual/). Gắn mã Jira và liên kết đến phiên bản sơ đồ đã rà soát để người đọc kiểm tra được thay đổi.

Trong bộ tài liệu này, Use Case, Activity, Package, Class và Sequence là sơ đồ UML. Sơ đồ ngữ cảnh, luồng màn hình và ERD bổ sung góc nhìn về ranh giới hệ thống, điều hướng và dữ liệu.
