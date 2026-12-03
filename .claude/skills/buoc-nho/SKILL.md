---
name: buoc-nho
description: Quy trình làm MỘT bước nhỏ trong PLAN.md của plugin Biểu cảm mặt C4D — từ code tới chờ người dùng test, rồi commit khi được đồng ý. Dùng khi bắt đầu bước mới trong PLAN.md, hoặc khi người dùng báo đã test xong một bước.
---

# Làm một bước nhỏ

## A. Bắt đầu bước
1. Đọc `MAP.md`, `PLAN.md`, `SPEC.md`. Chọn bước ⏳ đầu tiên (hoặc bước người dùng chỉ định).
2. Nói ngắn cho người dùng: bước này làm gì, ID chức năng nào trong SPEC.
3. Viết code trong `livrables/BieuCamMat/` theo `.claude/rules/c4d-python.md`.
4. Kiểm tra: `python3 -m py_compile <file>`, rồi xoá `__pycache__`.
5. Gọi agent `kiem-tra-c4d` review code. Sửa mọi lỗi nghiêm trọng nó báo.
6. Cập nhật `livrables/HUONG_DAN.md` (cách thử bước này, từng thao tác trong C4D).
7. Cập nhật `PLAN.md` (bước → 🧪), `SPEC.md` (chức năng → 🧪), `MAP.md` nếu có file mới,
   và `contexte/decisions.md` nếu có quyết định mới.
8. Báo người dùng: đã làm gì, **chưa test trong C4D**, cách thử, cần gửi lại gì (Console `Shift+F10`).
9. **Không commit/push** khi người dùng chưa đồng ý.

## B. Người dùng báo kết quả test
- **Lỗi:** đọc lỗi Console → sửa → quay lại A.4.
- **Ổn:** đánh dấu ✅ trong `PLAN.md` và `SPEC.md`, cập nhật "Đang làm",
  rồi commit (tin nhắn tiếng Việt) và push lên nhánh làm việc trong `CLAUDE.md`.
