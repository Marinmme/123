# SPEC — Plugin Biểu cảm mặt cho Cinema 4D R26

> Plugin **phải làm gì**. Kế hoạch làm từng bước ở `PLAN.md`.
> Muốn đổi SPEC thì người dùng phải đồng ý trước, rồi ghi lý do vào `contexte/decisions.md`.

## 1. Mục tiêu
Mặt nhân vật có sẵn trong C4D R26 thể hiện được cảm xúc **cười, buồn, giận**,
**môi chuyển động**. Người dùng không biết code vẫn làm được bằng nút bấm và thanh trượt.

## 2. Môi trường
| Mục | Giá trị |
|---|---|
| Phần mềm | Cinema 4D R26 (Python 3.9) |
| Dạng plugin | Python `.pyp`, thư mục `livrables/BieuCamMat/` |
| Thư viện | Chỉ những gì có sẵn trong C4D (`c4d`). Không dùng thư viện ngoài |
| Nhân vật | Có sẵn; mặt là mesh riêng, chưa có Pose Morph |

## 3. Chức năng
Trạng thái: ✅ xong & đã test · 🧪 có code, chờ test · ⏳ chưa làm · 💡 đề xuất, chờ duyệt

| ID | Chức năng | Tiêu chí đạt | Trạng thái |
|---|---|---|---|
| F1 | Lệnh "Tạo Pose Morph": gắn tag + pose Base, Cười, Buồn, Giận | Chọn mặt → bấm → tag có 4 pose; mặt không đổi hình | 🧪 |
| F2 | Bảng điều khiển có thanh trượt Cười / Buồn / Giận (0–100%) | Kéo thanh → mặt đổi ngay trong viewport | ⏳ |
| F3 | Pose môi "Mở miệng" để môi chuyển động | Kéo thanh → môi mở/đóng mượt | ⏳ |
| F4 | Nút "Mặt bình thường" đưa mọi thanh về 0 | Bấm → mặt về Base | ⏳ |
| F5 | Nút "Ghi keyframe" tại frame hiện tại | Phát timeline → cảm xúc đổi theo key | 💡 |

## 4. Yêu cầu chung
- **Không phá dữ liệu:** không sửa tag/pose đã có; mọi thao tác hoàn tác được bằng `Ctrl+Z`.
- **Tiếng Việt:** tên menu, nút, thông báo, hướng dẫn. Tên trong code không dấu.
- **Báo lỗi dễ hiểu:** nói rõ người dùng phải bấm gì để sửa, không hiện lỗi kỹ thuật thô.
- **Không chứa bí mật:** không có key, token hay mật khẩu trong code, tài liệu hoặc commit.

## 5. Ngoài phạm vi
- Tự nặn hình biểu cảm bằng AI hoặc tự động.
- Lip-sync theo file âm thanh.
- Hỗ trợ bản C4D khác R26 (chưa cam kết).
