# -*- coding: utf-8 -*-
"""Bieu Cam Mat - buoc 1 (Cinema 4D R26).

Lenh: chon mat nhan vat -> bam lenh -> gan Pose Morph
va tao san 3 pose: Cuoi, Buon, Gian.
"""
import c4d

# ID 1000001-1000010 la vung ID danh cho thu nghiem cua Maxon.
# Khi phat hanh that, can xin ID rieng tai developers.maxon.net.
PLUGIN_ID = 1000001
PLUGIN_NAME = "Biểu cảm mặt - Tạo Pose Morph"
PLUGIN_HELP = "Gắn Pose Morph và tạo sẵn 3 pose: Cười, Buồn, Giận"

POSE_NAMES = ["Cười", "Buồn", "Giận"]


def find_pose_morph_tag(obj):
    tag = obj.GetFirstTag()
    while tag:
        if tag.CheckType(c4d.Tposemorph):
            return tag
        tag = tag.GetNext()
    return None


class TaoPoseMorph(c4d.plugins.CommandData):

    def Execute(self, doc):
        obj = doc.GetActiveObject()

        if obj is None:
            c4d.gui.MessageDialog("Chưa chọn đối tượng.\n"
                                  "Hãy bấm chọn mặt nhân vật trong Object Manager.")
            return True

        if not isinstance(obj, c4d.PolygonObject):
            c4d.gui.MessageDialog("'%s' chưa phải lưới đa giác (polygon).\n"
                                  "Chọn nó rồi bấm phím C (Make Editable), "
                                  "sau đó chạy lại." % obj.GetName())
            return True

        # Khong ghi de: neu da co Pose Morph thi dung lai.
        if find_pose_morph_tag(obj) is not None:
            c4d.gui.MessageDialog("'%s' đã có Pose Morph rồi.\n"
                                  "Plugin không sửa tag có sẵn để tránh mất dữ liệu."
                                  % obj.GetName())
            return True

        doc.StartUndo()
        tag = c4d.BaseTag(c4d.Tposemorph)
        tag.SetName("Biểu cảm")
        obj.InsertTag(tag)
        doc.AddUndo(c4d.UNDOTYPE_NEWOBJ, tag)

        tag[c4d.ID_CA_POSE_POINTS] = True   # morph theo vi tri diem
        tag.InitMorphs()

        # Pose 0 = Base (mat binh thuong, luu hinh hien tai)
        base = tag.AddMorph()
        base.Store(doc, tag, c4d.CAMORPH_DATA_FLAGS_POINTS)

        for name in POSE_NAMES:
            morph = tag.AddMorph()
            morph.SetName(name)
            morph.Store(doc, tag, c4d.CAMORPH_DATA_FLAGS_POINTS)

        tag.UpdateMorphs()
        doc.EndUndo()

        doc.SetActiveTag(tag)
        c4d.EventAdd()

        c4d.gui.MessageDialog("Xong! Đã tạo Pose Morph với 3 pose: %s.\n\n"
                              "Bước tiếp: nặn hình mặt cho từng pose "
                              "(xem HUONG_DAN.md)." % ", ".join(POSE_NAMES))
        return True


if __name__ == "__main__":
    ok = c4d.plugins.RegisterCommandPlugin(
        id=PLUGIN_ID,
        str=PLUGIN_NAME,
        info=0,
        icon=None,
        help=PLUGIN_HELP,
        dat=TaoPoseMorph())
    if not ok:
        print("[BieuCamMat] Không đăng ký được plugin.")
