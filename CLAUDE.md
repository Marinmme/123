# CLAUDE.md — Dự án plugin biểu cảm khuôn mặt cho Cinema 4D

## Mục tiêu
Làm plugin cho Cinema 4D R26 giúp khuôn mặt nhân vật có cảm xúc:
cười, buồn, giận, môi chuyển động.
Thành công = bấm nút/kéo thanh trượt trong C4D, mặt nhân vật đổi cảm xúc rõ ràng.

## Người dùng
- Chủ dự án tự dùng.
- Biết C4D mức cơ bản (học qua mạng), **không biết code**.
- Vì vậy: mọi thứ phải bấm là chạy, không bắt người dùng sửa code.
  Hướng dẫn viết từng bước, có chỉ rõ menu nào, nút nào.

## Bối cảnh kỹ thuật
- Cinema 4D **R26** → Python 3.9, API `c4d` của R26.
- Nhân vật đã có sẵn. Khuôn mặt là mesh riêng, **chưa có Pose Morph**.
- Plugin dạng `.pyp` (Python plugin), cài qua thư mục plugins của C4D.

## Quy tắc bắt buộc
1. **Đọc `MAP.md` trước** khi tìm file hoặc thêm file. Không đoán cấu trúc.
   Làm chức năng thì đọc `SPEC.md` (làm gì) và `PLAN.md` (đang ở bước nào).
2. **Đổi cấu trúc thì cập nhật `MAP.md`** ngay trong cùng lần thay đổi
   (thêm/xoá/đổi tên file hoặc thư mục).
3. **Quyết định quan trọng ghi vào `contexte/decisions.md`**
   (ngày, quyết định, lý do). Không xoá quyết định cũ — chỉ thêm dòng mới.
4. **Không ghi đè dữ liệu có sẵn.** Đọc file trước khi sửa. Không tạo file thừa.
5. **Ngôn ngữ:** trao đổi, tài liệu, giao diện plugin bằng **tiếng Việt**.
   Tên biến/hàm/file code dùng chữ không dấu (ASCII) để C4D chạy ổn định.
6. Không dùng thư viện ngoài; chỉ dùng thứ có sẵn trong C4D R26.
   Quy tắc code chi tiết: `.claude/rules/c4d-python.md` (tự áp dụng khi sửa `livrables/**/*.pyp`).
7. **Bí mật:** không bao giờ ghi key, token, mật khẩu vào code, tài liệu hay commit.
   `.gitignore` chặn file bí mật; hook `.claude/hooks/chan-bi-mat.sh` chặn commit có dấu hiệu bí mật.
   Bị hook chặn thì không lách: gỡ khỏi stage và báo người dùng.

## Cách làm việc
- Mỗi bước theo skill **`/buoc-nho`**; review code bằng agent **`kiem-tra-c4d`** (không có C4D để chạy thử).
- Làm **từng bước nhỏ**. Mỗi bước: giải thích ngắn → làm → hướng dẫn thử trong C4D.
- Chờ người dùng báo "ổn" rồi mới làm bước tiếp.
- **Chỉ commit + push lên GitHub khi người dùng đã test và đồng ý.**
- Nhánh làm việc: `claude/professional-project-setup-iuvyrf`.

## Thư mục
- `contexte/` — bối cảnh, yêu cầu, quyết định.
- `livrables/` — sản phẩm giao cho người dùng (plugin, hướng dẫn).
- Chi tiết: xem `MAP.md`.
