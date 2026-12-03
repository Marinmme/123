---
paths:
  - "livrables/**/*.pyp"
  - "livrables/**/*.py"
---
# Quy tắc code plugin C4D R26

- Chỉ dùng API của **Cinema 4D R26 / Python 3.9**. Không dùng cú pháp Python 3.10+ (`match`, `X | Y` trong type hint).
- Chỉ dùng module `c4d` có sẵn. Không `pip`, không thư viện ngoài.
- Dòng đầu file: `# -*- coding: utf-8 -*-`. Chữ hiển thị tiếng Việt có dấu; tên biến, hàm, file thì không dấu.
- Mọi thay đổi scene phải nằm giữa `doc.StartUndo()` và `doc.EndUndo()`, có `doc.AddUndo(...)`, rồi gọi `c4d.EventAdd()`.
- Không sửa, không xoá tag/pose có sẵn của người dùng. Gặp tag có sẵn thì báo và dừng.
- Báo lỗi bằng `c4d.gui.MessageDialog` tiếng Việt, nói rõ người dùng phải bấm gì.
- Plugin ID: chỉ dùng ID thử nghiệm 1000001–1000010 cho tới khi có ID thật (xem `contexte/decisions.md`).
- Sau khi sửa: chạy `python3 -m py_compile <file>`, rồi xoá `__pycache__`.
