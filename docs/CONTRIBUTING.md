# Gửi sơ đồ và mã nguồn để Thái duyệt trên GitHub

**Mỗi thành viên tạo một fork, mỗi việc Jira tạo một nhánh trên fork đó.** Fork là bản sao của kho nhóm trong tài khoản GitHub của bạn. Nhánh chứa thay đổi của một nhiệm vụ. Pull request (PR) là đề nghị đưa thay đổi vào [kho gốc của nhóm](https://github.com/fitnguyenthaiz/project_cnpm_group_i). Chỉ Thái đẩy nhánh lên kho gốc, gộp PR và tạo thẻ phiên bản theo mục 1 của `Odoo/CUSTOMIZATION_GUIDE.md`.

| Người làm | `origin` trỏ tới | Nơi lấy bản chung | Nơi đẩy nhánh làm việc |
| --- | --- | --- | --- |
| Thái | `fitnguyenthaiz/project_cnpm_group_i` | `origin/main` | Nhánh riêng trên kho gốc |
| Tuấn, Trung, Thịnh, Thanh | Fork của chính mình | `upstream/main` | Nhánh riêng trên fork của mình |

Chạy từng khối trong PowerShell và đọc kết quả. Nếu Git báo lỗi, dừng ở lệnh đó. Không đẩy `.env`, `config/odoo.conf`, mật khẩu, bản sao cơ sở dữ liệu, dữ liệu thật hoặc ảnh chứa thông tin riêng lên GitHub.

## 1. Thái đưa bộ tài liệu ban đầu lên trước

Các tệp `docs/` trên máy chỉ hiện trên nhánh chung khi PR đã được gộp. Trong bản sao hiện có của Thái, kiểm tra `origin` là kho của `fitnguyenthaiz` và những thay đổi cần gửi đều nằm trong `docs/`. Nếu `git diff --cached --name-only` liệt kê tệp đã chọn từ việc khác, xử lý việc đó riêng trước.

```powershell
Set-Location -LiteralPath "$HOME\Documents\Software Dev\project_cnpm_group_i"
git remote -v
git status --short --branch
git diff --cached --name-only
```

Tạo nhánh dành riêng cho bộ tài liệu. Lệnh `--no-track` giúp nhánh mới chưa theo dõi `main`. Lần đẩy đầu tiên sẽ thiết lập nhánh theo dõi bằng `-u`.

```powershell
git fetch origin
git switch -c docs/thai/bo-tai-lieu-ban-dau --no-track origin/main
git add -- docs/
git diff --cached --stat
git diff --cached --check
```

Đọc danh sách tệp và kiểm tra nội dung đã chọn bằng `git diff --cached`. Nếu đúng, thực hiện tiếp hai lệnh sau.

```powershell
git commit -m "docs: khởi tạo tài liệu thiết kế STD-MF-02"
git push -u origin docs/thai/bo-tai-lieu-ban-dau
```

Trên GitHub, chọn **Compare & pull request**. Chọn `base: main` và `compare: docs/thai/bo-tai-lieu-ban-dau` trong cùng kho gốc. Kiểm tra **Files changed**, tạo PR, nhờ một bạn đọc và góp ý. Thái gộp PR khi đủ điều kiện ở mục 5. Kiểm tra `docs/` đã có trên `main` rồi báo nhóm đồng bộ. Thái tiếp tục dùng `origin/main` cho các nhiệm vụ sau.

## 2. Mỗi thành viên tạo fork một lần

1. Đăng nhập tài khoản GitHub cá nhân, mở kho gốc, chọn **Fork → Create a new fork**. Chọn tài khoản của mình làm chủ sở hữu, giữ tên `project_cnpm_group_i` và chọn **Create fork**. Nếu đã có fork, mở fork và chọn **Sync fork → Update branch** trên `main` khi có cập nhật.
2. Mở PowerShell trong thư mục muốn lưu dự án. Nếu đã có bản sao kho gốc, chọn một thư mục trống khác để giữ nguyên công việc hiện có. Nếu đã clone đúng fork, chỉ kiểm tra `git remote -v` và thêm `upstream` khi còn thiếu.
3. Để tạo bản sao mới, nhập tên đăng nhập GitHub khi PowerShell hỏi. Không nhập ký tự `@`.

```powershell
$taiKhoan = Read-Host 'Tên đăng nhập GitHub của bạn'
git clone "https://github.com/$taiKhoan/project_cnpm_group_i.git"
Set-Location -LiteralPath '.\project_cnpm_group_i'
git remote add upstream https://github.com/fitnguyenthaiz/project_cnpm_group_i.git
git remote -v
```

`origin` phải chứa tên bạn và `upstream` phải chứa `fitnguyenthaiz`. Nếu `origin` là kho gốc trên máy thành viên, hãy kiểm tra lại thư mục đã mở trước khi đẩy bài.

## 3. Tuấn làm một nhiệm vụ mẫu

Dùng mã Jira thực tế của mình thay cho `NIC-8` trong ví dụ. Từ thư mục dự án, kiểm tra `git status --short` không còn thay đổi của việc trước. Lấy bản mới nhất từ nhóm rồi tạo nhánh theo mẫu `docs/tên/mã-jira-nội-dung`, viết không dấu. Khi làm chức năng có thể đổi `docs/` thành `feat/`.

```powershell
git status --short
git fetch upstream
git switch -c docs/tuan/NIC-8-use-case --no-track upstream/main
git branch --show-current
```

Tuấn dùng diagrams.net để lưu nguồn `docs/SRS/diagrams/UC-02.drawio` và xuất hình `docs/SRS/diagrams/UC-02.svg`. Tạo thư mục `diagrams` nếu còn thiếu. Mở lại cả hai tệp, kiểm tra dấu tiếng Việt, tên tác nhân, mũi tên và ranh giới chức năng. Chỉ chọn hai tệp của việc này.

```powershell
git add -- docs/SRS/diagrams/UC-02.drawio docs/SRS/diagrams/UC-02.svg
git diff --cached --stat
git status --short
```

Nếu danh sách đúng, lưu và đẩy lên fork cá nhân.

```powershell
git commit -m "NIC-8: vẽ Use Case thiết kế bố cục và xem trước"
git push -u origin docs/tuan/NIC-8-use-case
```

**Có thể thao tác hoàn toàn trên web.** Trong fork cá nhân, đồng bộ `main` bằng **Sync fork → Update branch**. Mở danh sách nhánh, gõ `docs/tuan/NIC-8-use-case` rồi chọn tạo nhánh từ `main`. Trên nhánh mới, mở `docs/SRS/diagrams/`, chọn **Add file → Upload files**, tải lên hai tệp và chọn **Commit changes** trên nhánh nhiệm vụ. Nếu thư mục chưa có, tải thư mục chứa tệp lên từ cấp cha, kiểm tra đúng đường dẫn trước khi lưu. Tiếp tục ở mục 4.

## 4. Gửi PR và sửa theo góp ý

1. Ở kho gốc, chọn **Pull requests → New pull request → compare across forks**. Đặt **base repository** là `fitnguyenthaiz/project_cnpm_group_i`, **base** là `main`, **head repository** là fork của Tuấn và **compare** là `docs/tuan/NIC-8-use-case`.
2. Đọc phần thay đổi rồi chọn **Create pull request**. Tiêu đề mẫu là `[NIC-8][STD-MF-02] Sơ đồ Use Case thiết kế và xem trước`. Ghi mã Jira, yêu cầu liên quan, tệp đã sửa, cách kiểm tra và điểm còn cần thống nhất. Dán liên kết PR vào nhiệm vụ Jira. Không đưa nội dung riêng của lớp lên kho công khai.
3. Thái mở **Files changed → Review changes**. Nếu còn thiếu, chọn **Request changes** và chỉ rõ vị trí cần sửa. Tuấn sửa trên cùng nhánh, xuất lại SVG, chạy lại `git add` cho hai tệp, sau đó chạy `git commit -m "NIC-8: cập nhật sơ đồ theo góp ý"` và `git push`. GitHub tự cập nhật PR hiện có.
4. Khi đạt yêu cầu, Thái chọn **Approve → Submit review** cho PR của thành viên rồi **Merge pull request → Confirm merge**, hoặc **Squash and merge** nếu nhóm muốn gộp các lần sửa thành một commit. Kiểm tra kết quả trên `main` và cập nhật Jira.

**Nếu nhánh đang làm cần thay đổi mới của nhóm**, lưu các chỉnh sửa thành commit, giữ nguyên nhánh nhiệm vụ, chạy `git fetch upstream` rồi `git merge upstream/main`. Nếu có xung đột, phối hợp với người sửa cùng tệp và kiểm tra lại cả nguồn lẫn ảnh trước khi đẩy. Khi chưa chắc cách giải quyết, dùng `git merge --abort` trong lúc Git đang chờ xử lý xung đột. Không đẩy cưỡng bức.

**Sau khi PR được gộp**, thành viên cập nhật `main` của bản sao và fork như dưới đây. Nếu `--ff-only` báo hai nhánh đã phân kỳ, dừng để kiểm tra các commit riêng. Mỗi việc tiếp theo bắt đầu từ mục 3 với tên nhánh mới.

```powershell
git switch main
git fetch upstream
git merge --ff-only upstream/main
git push origin main
```

Lệnh cuối ở đây chỉ dành cho fork cá nhân. Trên máy Thái, sau khi gộp PR, dùng `git switch main` rồi `git pull --ff-only origin main`.

## 5. Thái kiểm soát việc gộp vào main

**Phương án phù hợp khi Thái là người duy nhất có quyền ghi.** Với kho công khai thuộc tài khoản cá nhân, thành viên có thể fork và gửi PR mà không cần quyền ghi ở kho gốc. Thái kiểm tra **Settings → Collaborators** vì người được thêm làm collaborator có thể đẩy thay đổi và gộp PR. Giữ quyền ghi ở kho gốc cho Thái. Khi đó mỗi thành viên chỉ đẩy lên fork cá nhân và chờ Thái gộp.

Để tránh đẩy nhầm vào `main`, Thái có thể vào **Settings → Branches → Add classic branch protection rule**, nhập `main`, bật **Require a pull request before merging** và **Do not allow bypassing the above settings**. Giữ **Allow force pushes** và **Allow deletions** ở trạng thái tắt. Nếu chỉ Thái có quyền ghi và cần tự mở PR, để **Require approvals** và **Require review from Code Owners** tắt. Thái vẫn duyệt PR của thành viên bằng tay. Khi Thái là tác giả, một bạn khác nhận xét trước khi Thái gộp. Cấu hình này buộc mọi thay đổi đi qua PR, còn việc bấm **Approve** là quy ước của nhóm.

**Nếu muốn GitHub bắt buộc có phê duyệt của Thái**, trước hết đưa tệp `.github/CODEOWNERS` vào `main` qua một PR riêng, với nội dung sau.

```text
* @fitnguyenthaiz
```

Sau đó bật **Require approvals** với một lượt duyệt, **Require review from Code Owners** và **Dismiss stale pull request approvals when new commits are pushed**. Quy tắc áp dụng theo tệp `CODEOWNERS` trên nhánh đích. Tệp này giúp chỉ định người duyệt, còn quyền gộp phụ thuộc vào quyền ghi và quy tắc nhánh.

**Lưu ý với PR do chính Thái mở.** GitHub không cho tác giả tự phê duyệt PR. Nếu Thái là người duyệt duy nhất và quy tắc bắt buộc áp dụng cả cho quản trị viên, PR của Thái sẽ bị chặn. Để vẫn giữ quyền ghi riêng cho Thái, dùng phương án đầu hoặc thống nhất cho một thành viên tiếp nhận thay đổi của Thái, kiểm tra rồi mở PR từ fork của bạn đó để Thái duyệt. Nếu nhóm cần người duyệt độc lập có quyền ghi, phải thống nhất lại với giảng viên trước vì điều này mở rộng quyền ở kho gốc.

## 6. Đổi tên nhánh trên fork cá nhân

**Giữ tên nhánh nguồn trong khi PR còn mở.** Theo [hướng dẫn đổi tên nhánh của GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch), đổi tên nhánh nguồn trên GitHub sẽ đóng PR đó. Để giữ nhận xét và lịch sử trao đổi, hãy đẩy bản sửa lên cùng nhánh cho đến khi gộp. Nếu chỉ cần tên rõ hơn cho công việc tiếp theo, có thể đặt tên ngay khi tạo nhánh mới.

Ví dụ, tên `docs/NIC-9-form-activity-and-screen-flow` mô tả cả sơ đồ hoạt động lẫn luồng màn hình. Đây là gợi ý đặt tên ngắn gọn theo loại công việc, mã Jira và nội dung. Tên tài khoản đã xuất hiện ở phần thông tin fork.

Nếu vẫn muốn đổi tên nhánh cũ sau khi gộp và nhánh còn tồn tại, thực hiện trong **fork của người tạo nhánh**.

1. Mở kho cá nhân trên GitHub. Mở danh sách nhánh rồi chọn **View all branches**.
2. Tìm đúng nhánh công việc, chọn **… → Rename branch**, nhập tên mới rồi xác nhận **Rename branch**.
3. Nếu máy cá nhân có bản sao của nhánh đó và `origin` trỏ đến fork, chạy các lệnh dưới đây trong thư mục dự án để đồng bộ tên. Ví dụ áp dụng khi nhánh cũ có tên `docs/thanh/NIC-9-flow`.

```powershell
git branch -m docs/thanh/NIC-9-flow docs/NIC-9-form-activity-and-screen-flow
git fetch origin
git branch --set-upstream-to=origin/docs/NIC-9-form-activity-and-screen-flow docs/NIC-9-form-activity-and-screen-flow
git branch -vv
```

## Tài liệu chính thức

- [Quyền trên kho cá nhân](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) và [quy tắc bảo vệ nhánh](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- [Cấu hình upstream](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/configuring-a-remote-repository-for-a-fork), [đồng bộ fork](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork) và [tạo nhánh với git switch](https://git-scm.com/docs/git-switch).
- [Tạo PR từ fork](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork), [duyệt PR](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/approving-a-pull-request-with-required-reviews) và [CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).
