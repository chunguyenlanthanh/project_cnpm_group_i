# Khảo sát và quyết định trước khi triển khai STD-MF-02

**Cập nhật ngày 29/12/2026 · Thái · NIC-12.** Căn cứ gồm đề bài Studio, bộ tài liệu đã đưa lên nhánh chính, hai PR của Thanh và Tuấn, cùng kết quả thiết lập Studio Lab trước đó. [Phiếu rà soát](../meetings/2026-12-29-NIC-12-ra-soat-thiet-ke.md) ghi những nội dung cần phối hợp. Các đề xuất G0 chưa có xác nhận tập thể vẫn giữ trạng thái chờ.

## Phần đã quan sát và phần cần xây

| Hạng mục | Căn cứ hiện có | Kết luận cho thiết kế |
| --- | --- | --- |
| Nền tảng | Compose khai báo Odoo Community và PostgreSQL. Lần khảo sát trước đã kiểm tra phiên bản và trạng thái database. Trong lượt rà soát này Docker Engine đang dừng. | Dùng kết quả khảo sát trước làm căn cứ thiết kế. Kiểm tra lại môi trường khi chạy thử, chưa ghi kết quả kiểm thử mới. |
| Module nền | Lần thiết lập trước đã cài Liên hệ, ngôn ngữ tiếng Việt và Studio Lab. `web_studio` không cài được trên bản Community đã khảo sát. Chưa có `erp_studio_student` trong mã nguồn nhóm. | Phần đồ án cần add-on riêng dựa trên `base` và `web`. Studio Lab chỉ minh họa xem trước. |
| Biểu mẫu | Đã kiểm tra `base.view_partner_form` của `res.partner`, kể cả mô tả view dưới tài khoản thử trong lần thiết lập trước. | Có cơ sở kỹ thuật cho ví dụ Liên hệ. Việc chọn biểu mẫu chính thức còn chờ G0-2. |
| Trường mẫu | `name`, `phone`, `email` có kiểu `char`. `is_company` là `boolean`. Cả bốn không bắt buộc ở cấp model trong lần khảo sát. | Ba trường đầu dùng để hiển thị. `is_company` dùng làm nguồn điều kiện. TC-12 cần mẫu kiểm thử riêng và cần đối chiếu thêm điều kiện ở view. |
| Quyền xem trước | Studio Lab có hai lựa chọn R1/R2, hai mẫu M1/M2 và ba tài khoản thử. Lần thiết lập trước đã đối chiếu 8 tổ hợp qua quyền tài khoản và một trường hợp bị từ chối. | Chỉ là bằng chứng sơ bộ của bản thử. Quy tắc ẩn Email của Lab không thay quyền của ứng dụng Liên hệ. Chưa chứng minh TC-01 đến TC-18 của add-on đồ án đạt. |
| Lưu nháp | Class, ERD và hợp đồng đã đề xuất `LayoutDraft`, `LayoutItem`, `VisibilityRule`. Chưa có chức năng lưu tương ứng. | Cần xây dữ liệu nháp riêng. Cơ chế lưu lại các yêu cầu cũ chưa được thể hiện đầy đủ trong ERD. |
| Thư mục add-on | [Compose](../../compose.yaml) gắn `./addons` vào `/mnt/extra-addons`. Đề bài đặt add-on đồ án trong `custom_addons/erp_studio_student`. | Đề xuất giữ mount của các bài thực hành và thêm mount riêng cho `custom_addons`. Chưa sửa Compose, cấu hình hoặc volume trong NIC-12. |

## Các quyết định G0

| Mã | Quyết định hoặc phương án để rà soát | Trạng thái | Người theo dõi và bằng chứng cần bổ sung |
| --- | --- | --- | --- |
| G0-1 | Toàn dự án Studio gồm 5 luồng nghiệp vụ chính và 2 luồng AI. Sprint 3 tập trung STD-MF-02. | Đã được Thái xác nhận với giảng viên, ghi nhận trong biên bản trước. | Thái giữ phạm vi này khi tổng hợp kế hoạch các sprint. |
| G0-2 | Liên hệ, `res.partner`, `base.view_partner_form`. Ba trường hiển thị và một trường nguồn điều kiện như bảng trên. | Đã xác minh ví dụ kỹ thuật. Chờ thống nhất phạm vi chính thức. | Tuấn và Trung xác nhận danh sách được dùng, cách đọc view sau kế thừa và phạm vi công ty. |
| G0-3 | Quyền xem trước là phần giao giữa quyền thật của người gọi và vai trò mẫu. R2 loại Email. R1 không cấp thêm quyền. | Đã có bản thử. Chờ chốt ma trận quyền của add-on đồ án. | Thịnh và Thái xác nhận quyền ở mức chức năng, bản ghi, công ty, trường và trường nguồn điều kiện. Bổ sung thử khác công ty và thu hồi quyền. |
| G0-4 | Widget đề xuất gồm mặc định cho `char`, `phone` và `email`. Điều kiện chỉ dùng `eq` với giá trị Boolean trên `is_company`. | Chờ nhóm chốt danh sách. | Thanh và Tuấn thống nhất cách ghi widget mặc định trong schema, mẫu đúng/sai và màn hình sửa lỗi. Trong API minh họa hiện dùng mã `char`. |
| G0-5 | Nhóm phẳng, mỗi mục tối đa một điều kiện. Chỉ lưu nháp, có mô tả tác động, kiểm tra thay đổi đồng thời và xử lý yêu cầu gửi lại. | Chưa đủ thiết kế để hiện thực thao tác ghi. | Trung và Thịnh chốt lịch sử khóa, nội dung so sánh, thời hạn giữ, cách đối chiếu hiệu lực xem trước và mẫu TC-12. Cập nhật đồng bộ Class, ERD và Sequence lưu. |
| G0-6 | Add-on đồ án theo đường dẫn đề bài. Giữ nguyên nơi gắn các add-on thực hành. | Đã chỉ ra chênh lệch cấu hình. Chưa kiểm tra cài/upgrade add-on đồ án. | Thái chuẩn bị mount, `addons_path`, cách quay lại cấu hình và bằng chứng cài trên database thử trước khi áp dụng. |

## Ví dụ chung đang dùng để đối chiếu

| Lựa chọn | M1 · Doanh nghiệp | M2 · Cá nhân |
| --- | --- | --- |
| R1 khi người gọi có quyền đọc cả ba trường | Tên, Điện thoại, Email | Tên, Email |
| R2 hạn chế Email | Tên, Điện thoại | Tên |

Nếu người gọi không có quyền đọc Email, R1 vẫn loại Email. Nếu không có quyền đọc trường nguồn `is_company`, phương án TC-18 là loại cả mục Điện thoại trước khi đánh giá điều kiện trên M1 lẫn M2. Cảnh báo cũng phải giữ giới hạn quyền này.

## Kết luận để bắt đầu triển khai

Có thể chuẩn bị khung add-on, giao diện tĩnh bốn màn hình, định dạng dữ liệu trao đổi và bộ kiểm tra cấu hình với danh sách cho phép được truyền rõ ràng. Phần tích hợp đọc view cần kiểm tra trên môi trường thử đúng quyền trước khi sử dụng dữ liệu thật. [Kiến trúc](../SWD/README.md) ghi cụ thể các bước và điều kiện phụ thuộc.

Trước khi triển khai chính thức quyền xem trước, chốt G0-2 đến G0-4. Trước khi viết chức năng lưu, chốt G0-5 và cập nhật mô hình dữ liệu. Trước khi cài add-on đồ án, hoàn tất G0-6. Chưa có căn cứ nghiệm thu toàn bộ STD-MF-02 hoặc hai luồng AI.
