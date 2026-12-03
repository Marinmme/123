# Hướng dẫn — Plugin Biểu cảm mặt (Cinema 4D R26)

## Bước 1: Cài plugin
1. Mở C4D R26 → menu **Edit → Preferences** (phím tắt `Ctrl+E`).
2. Mục **Plugins** → bấm **Add Folder...**
3. Chọn thư mục `livrables` của dự án này (thư mục chứa `BieuCamMat`).
4. Tắt C4D rồi mở lại.
5. Vào menu **Extensions** → thấy **Biểu cảm mặt - Tạo Pose Morph** là cài được.

> Không thấy? Mở **Extensions → Console** (`Shift+F10`), chụp lỗi gửi lại.

## Bước 2: Tạo Pose Morph cho mặt
1. Mở file nhân vật. Bấm chọn **mặt** trong Object Manager.
2. Nếu mặt có biểu tượng đối tượng tham số (không phải tam giác lưới), bấm `C` để Make Editable.
3. Menu **Extensions → Biểu cảm mặt - Tạo Pose Morph**.
4. Hiện thông báo "Xong!" → mặt có tag **Biểu cảm** với 4 pose: Base, Cười, Buồn, Giận.

## Bước 3: Nặn hình từng cảm xúc
1. Bấm vào tag **Biểu cảm**. Trong Attribute Manager, tab **Tag**, đặt **Mode = Edit**.
2. Trong danh sách pose, bấm chọn **Cười**.
3. Dùng công cụ di chuyển điểm hoặc Sculpt, kéo khoé môi lên, má nhô lên.
4. Làm tương tự với **Buồn** (khoé môi xuống, lông mày chụm) và **Giận** (lông mày hạ, môi mím).
5. **Không sửa pose Base**, vì Base là mặt bình thường.

## Bước 4: Thử
1. Đặt **Mode = Animate**.
2. Kéo thanh trượt **Cười / Buồn / Giận** (0% → 100%). Mặt phải đổi theo.

## Lưu ý
- Nếu mặt đã có Pose Morph, plugin sẽ dừng lại, không sửa tag cũ.
- Bấm `Ctrl+Z` để huỷ tag vừa tạo.
