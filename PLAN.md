# PLAN — Các bước làm

> Làm **từng bước nhỏ**. Mỗi bước: code → kiểm tra cú pháp → review (agent `kiem-tra-c4d`)
> → người dùng test trong C4D → ổn thì commit & push → đánh dấu ✅.
> Quy trình chi tiết: skill `/buoc-nho`. Chức năng tham chiếu ID trong `SPEC.md`.

| Bước | Nội dung | SPEC | Xong khi | Trạng thái |
|---|---|---|---|---|
| 1 | Lệnh tạo Pose Morph + 3 pose | F1 | Người dùng thấy tag 4 pose trên mặt nhân vật | 🧪 chờ test |
| 2 | Bảng điều khiển + 3 thanh trượt cảm xúc | F2 | Kéo thanh, mặt đổi | ⏳ |
| 3 | Thêm pose môi "Mở miệng" + thanh trượt | F3 | Môi mở/đóng mượt | ⏳ |
| 4 | Nút "Mặt bình thường" | F4 | Bấm, mặt về Base | ⏳ |
| 5 | (Nếu duyệt) Ghi keyframe | F5 | Phát timeline, cảm xúc đổi | 💡 |
| 6 | Đóng gói: xin plugin ID thật, hoàn thiện hướng dẫn | — | Cài trên máy sạch chạy được | ⏳ |

## Đang làm
Bước 1, chờ người dùng test trong C4D.
