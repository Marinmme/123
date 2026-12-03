# MAP.md — Bản đồ dự án

> Cập nhật file này mỗi khi thêm/xoá/đổi tên file hoặc thư mục.

```
123/
├── CLAUDE.md              Quy tắc làm việc cho Claude (đọc đầu tiên)
├── MAP.md                 Bản đồ này
├── SPEC.md                Plugin phải làm gì: chức năng F1–F5, tiêu chí đạt, trạng thái
├── PLAN.md                Các bước làm, bước nào đang làm
├── .gitignore             Chặn commit bí mật, file rác Python/OS/C4D backup
├── .claude/               Cấu hình harness cho Claude Code
│   ├── settings.json      Quyền (cấm đọc .env/khoá, cấm force push) + đăng ký hook
│   ├── hooks/
│   │   └── chan-bi-mat.sh Chặn `git commit` nếu stage có file/chuỗi bí mật
│   ├── rules/
│   │   └── c4d-python.md  Quy tắc code C4D R26, tự áp dụng cho livrables/**/*.pyp
│   ├── skills/
│   │   └── buoc-nho/SKILL.md   Quy trình 1 bước: code → review → chờ test → commit
│   └── agents/
│       └── kiem-tra-c4d.md     Agent review code R26 (chỉ đọc, không sửa)
├── README.md              File có sẵn (giữ nguyên)
├── demo.txt               File có sẵn, rỗng (giữ nguyên)
├── contexte/              Bối cảnh & quyết định
│   ├── brief.md           Tóm tắt 5 câu trả lời: mục tiêu, người dùng, đầu ra, cách làm, quy tắc
│   └── decisions.md       Nhật ký quyết định quan trọng
└── livrables/             Sản phẩm giao — thêm thư mục này vào Plugins của C4D
    ├── .gitkeep           Giữ thư mục trong git
    ├── HUONG_DAN.md       Hướng dẫn cài + dùng plugin (tiếng Việt)
    └── BieuCamMat/        Plugin
        └── bieucam.pyp    Lệnh "Tạo Pose Morph": gắn tag + 3 pose Cười/Buồn/Giận
```

## Tìm nhanh
| Cần gì | Xem ở đâu |
|---|---|
| Quy tắc, cách làm | `CLAUDE.md` |
| Plugin phải làm gì | `SPEC.md` |
| Đang ở bước nào | `PLAN.md` |
| Quy tắc viết code C4D | `.claude/rules/c4d-python.md` |
| Bảo mật (quyền, hook, ignore) | `.claude/settings.json`, `.claude/hooks/`, `.gitignore` |
| Yêu cầu gốc của dự án | `contexte/brief.md` |
| Vì sao chọn cách này | `contexte/decisions.md` |
| Plugin để cài vào C4D | `livrables/BieuCamMat/` |
| Cách cài, cách dùng | `livrables/HUONG_DAN.md` |
