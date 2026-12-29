# Đặc tả yêu cầu phần mềm · SRS

Đọc [ca sử dụng](STD-MF-02.md) để biết người thiết kế cần đạt kết quả gì. Đọc [Fit–Gap](Fit-Gap.md) để nhận biết phần đã đối chiếu với Odoo. Dùng [bảng truy vết](Traceability.md) khi kiểm tra các hình với thiết kế và ca kiểm thử.

| Hình | Câu hỏi cần trả lời | Bản chỉnh sửa |
|---|---|---|
| [BFD-02 · Phân rã chức năng](diagrams/BFD-02.svg) | STD-MF-02 gồm những nhóm chức năng nào và mỗi nhóm làm gì? | [XML cho draw.io](diagrams/BFD-02.xml) |
| [CTX-02 · Ngữ cảnh](diagrams/CTX-02.svg) | Ai tương tác với chức năng và Odoo cung cấp dữ liệu nào? | [draw.io](diagrams/CTX-02.drawio) |
| [UC-02 · Ca sử dụng](diagrams/UC-02.svg) | Người thiết kế được làm gì trong phạm vi STD-MF-02? | [draw.io](diagrams/UC-02.drawio) |
| [ACT-02 · Hoạt động](diagrams/ACT-02.svg) | Khi nào hệ thống từ chối, cảnh báo hoặc cho quay lại sửa? | [draw.io](diagrams/ACT-02.drawio) |
| [FLOW-02 · Luồng màn hình](diagrams/FLOW-02.svg) | Người dùng bấm gì để đi từ màn hình này đến màn hình tiếp theo? | [draw.io](diagrams/FLOW-02.drawio) |

Mã tệp `UC-02.drawio` chỉ sơ đồ ca sử dụng của **luồng số 02**. Bên trong sơ đồ, UC-01 đến UC-05 là năm thao tác do nhóm đặt mã nội bộ. Các mã chính thức của đề bài có tiền tố STD-.

## Sơ đồ phân rã chức năng (BFD)

![BFD của STD-MF-02 với năm nhóm chức năng và 25 chức năng con](diagrams/BFD-02.svg)

Đọc từ ô trên cùng xuống từng nhánh. Năm nhánh tương ứng với UC-01 đến UC-05 trong [đặc tả](STD-MF-02.md). Mỗi đường nối thể hiện quan hệ giữa một nhóm và chức năng con. Các số như 3.1 và 3.2 giúp tra cứu khi thảo luận. Nhóm đề xuất cách chia 25 chức năng con này dựa trên yêu cầu và các tình huống kiểm thử.

Ví dụ, để chỉ hiện Điện thoại khi liên hệ là doanh nghiệp, người thiết kế chọn trường Điện thoại ở mục 3.1 và trường xác định loại liên hệ ở mục 3.2. Khi xem trước, mục 4.2 giới hạn dữ liệu theo quyền, còn mục 4.3 áp dụng điều kiện vừa đặt. Nếu một trường bắt buộc bị ẩn mà vẫn trống, mục 4.4 cảnh báo và chặn duyệt. Lưu nháp ở nhánh 5 giữ nguyên biểu mẫu đang sử dụng. Việc duyệt và công bố thuộc STD-MF-04.

Dùng [ảnh PNG](diagrams/BFD-02.png) để chèn vào báo cáo. Để sửa sơ đồ, mở [tệp XML không nén](diagrams/BFD-02.xml) trong draw.io bằng **File → Open From → Device**. Sau khi sửa, xuất lại ảnh SVG và PNG cùng tên.

## Ranh giới dữ liệu của STD-MF-02

Phần ranh giới đọc và ghi được cập nhật trong [CTX-02](diagrams/CTX-02.svg), với [nguồn draw.io](diagrams/CTX-02.drawio). Người thiết kế gửi cấu hình cho STD-MF-02. Add-on đọc schema, quyền và mẫu được phép từ Odoo, chỉ ghi cấu hình gốc cùng tác động vào kho nháp khi lưu. Duyệt và công bố thuộc STD-MF-04. Xem [kết quả rà soát NIC-12](../meetings/2026-12-29-NIC-12-ra-soat-thiet-ke.md) trước khi dùng các hình để triển khai.

CTX-02 mô tả ngữ cảnh của riêng MF-02. Phần xử lý nội bộ và kho nháp được bao trong hộp hệ thống. Người duyệt cấu hình thuộc MF-04. Quản trị thiết lập giới hạn ở ngoài MF-02. Nhân viên sử dụng biểu mẫu hiện hành không trực tiếp tham gia luồng thiết kế này. R1/R2 và M1/M2 là tham số xem trước do người thiết kế chọn.

| Mã trên hình | Bên gửi → bên nhận | Dữ liệu trao đổi và giới hạn |
| --- | --- | --- |
| D01 | Người thiết kế → MF-02 | Form được chọn, bố cục gốc đang chỉnh, nhóm, thứ tự nhập, widget, điều kiện, tác động, vai trò/mẫu, mã nháp và phiên bản nếu mở lại. Lưu thêm khóa yêu cầu khi cần ghi. |
| D02 | MF-02 → người thiết kế | Schema hoặc bản nháp được quyền đọc, bản xem trước đã lọc, cảnh báo/lỗi và kết quả lưu. Trả lại kết quả cũ khi gửi lại cùng yêu cầu đã xử lý. |
| D03 | MF-02 → nền tảng Odoo | Yêu cầu đọc view sau kế thừa, model, trường, quyền và mẫu đã được cấp. Người gọi và công ty được xác định từ phiên máy chủ. |
| D04 | Nền tảng Odoo → MF-02 | Phạm vi truy cập thực tế, cấu trúc/kiểu trường, căn cứ nền và dữ liệu mẫu được phép đọc. MF-02 không sửa view hiện hành hoặc bản ghi mẫu. |
| D05 | Thiết lập giới hạn Studio → MF-02 | Danh mục form/trường, widget/toán tử và vai trò mẫu cho phép. Các lựa chọn chi tiết còn chờ G0. Luồng này không cấp quyền quản trị cho người thiết kế. |
| D06 | Luồng liên quan → MF-02 | Trường đã được phép dùng từ MF-01 hoặc đề xuất DSL từ MF-06 đã qua xem xét. Đây là liên kết dự kiến, chưa có API tích hợp. Trường còn ở dạng đề xuất chưa được tự đưa vào form đang dùng. |
| D07 | MF-02 → MF-04 | Mã và cấu hình nháp, căn cứ nền, mô tả tác động và cảnh báo để bước duyệt xử lý. Lưu nháp không tự gửi duyệt hoặc công bố. |

Các đường D01 đến D05 mô tả hợp đồng dự kiến của MF-02. D06 và D07 dùng nét đứt để phân biệt liên kết với các luồng được thiết kế tiếp. Toàn dự án vẫn giữ 5 luồng nghiệp vụ và 2 luồng AI, sơ đồ này không thay cho sơ đồ ngữ cảnh tổng thể của cả Studio.

## Đọc giao diện theo một ví dụ

![Bốn màn hình chọn biểu mẫu, chỉnh sửa, xem trước và lưu nháp](diagrams/FLOW-02.svg)

| Màn hình | Thao tác và phản hồi dự kiến | Nếu cần sửa |
|---|---|---|
| UI-01 | Chọn Liên hệ và phiên bản nền được phép. Máy chủ cung cấp danh sách trường hợp lệ. | Không có quyền thì dừng và thông báo, không trả cấu trúc ngoài phạm vi. |
| UI-02 | Đưa Tên lên đầu, chọn nhóm và widget, đặt thứ tự nhập, chỉ hiện Điện thoại khi là doanh nghiệp. | Chỉ rõ vị trí điều kiện sai và giữ phần hợp lệ đã nhập. |
| UI-03 | Xem cùng mẫu với R1 rồi R2. Xóa kết quả trước khi đổi vai trò. Chỉ hiển thị phản hồi mới nhất đúng với lựa chọn hiện hành. | Nút Sửa bố cục quay về UI-02. Mất quyền thì bỏ kết quả cũ. |
| UI-04 | Nhập mô tả tác động và lưu bản nháp. Hiện mã nháp, phiên bản và cảnh báo còn tồn tại. | Nếu bản nền đổi, giữ phần đang sửa riêng để đối chiếu và tải lại. |

## Cách lưu minh chứng

Lưu ảnh thật đã che thông tin riêng vào [images](images/README.md). Bản phác thảo chỉ minh họa hành vi mong muốn. Ghi rõ nguồn và việc cần xác nhận nếu ảnh khác với thiết kế.
