# Nhật ký quyết định

| Ngày | Quyết định | Lý do |
|---|---|---|
| 2026-12-03 | Plugin viết bằng Python (`.pyp`) cho C4D R26 | R26 hỗ trợ sẵn Python 3.9, không cần biên dịch, dễ cài |
| 2026-12-03 | Dùng Pose Morph tag của C4D để chứa các biểu cảm | Có sẵn trong C4D, mặt chưa có morph nên plugin sẽ giúp tạo |
| 2026-12-03 | Giao diện + tài liệu tiếng Việt; tên trong code không dấu | Theo yêu cầu người dùng; chữ có dấu trong code dễ lỗi |
| 2026-12-03 | Chỉ push GitHub sau khi người dùng test ổn | Theo yêu cầu cách làm việc |
| 2026-12-03 | Bước 1 = lệnh CommandData tạo Pose Morph + 3 pose (Base, Cười, Buồn, Giận) | Mặt chưa có morph; cần khung trước, người dùng tự nặn hình |
| 2026-12-03 | Dùng plugin ID thử nghiệm 1000001 | Vùng ID test của Maxon; xin ID thật khi phát hành |
| 2026-12-03 | Mặt đã có Pose Morph thì plugin dừng, không sửa | Quy tắc không ghi đè dữ liệu |
