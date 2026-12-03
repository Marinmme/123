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
| 2026-12-03 | Thêm SPEC.md (làm gì) + PLAN.md (làm theo thứ tự nào) | Tách yêu cầu khỏi tiến độ; mỗi bước tham chiếu ID chức năng |
| 2026-12-03 | Thêm 1 rule (code C4D R26), 1 skill (`/buoc-nho`), 1 agent (`kiem-tra-c4d`) | Không có C4D trên máy Claude → cần review kỹ + quy trình chờ người dùng test |
| 2026-12-03 | **Không** thêm MCP | Dự án không dùng dịch vụ ngoài; MCP cho C4D cần chạy trên máy người dùng, máy cloud không với tới. Xem lại khi cần |
| 2026-12-03 | Bảo mật: `.gitignore` + quyền deny trong settings + hook chặn commit có bí mật | Dự án hiện không có bí mật (đã quét); chặn từ đầu để không lọt sau này |
| 2026-12-03 | F5 (keyframe) để ở trạng thái đề xuất | Chưa có trong yêu cầu gốc; chờ người dùng duyệt |
