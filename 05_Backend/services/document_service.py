from docxtpl import DocxTemplate
from fastapi.responses import FileResponse
from datetime import datetime
import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

template_map = {
    "quyet_dinh": os.path.join(BASE_DIR, "..", "02_Templates", "quyet_dinh_template.docx"),
    "bao_cao": os.path.join(BASE_DIR, "..", "02_Templates", "bao_cao_template.docx"),
    "thong_bao": os.path.join(BASE_DIR, "..", "02_Templates", "thong_bao_template.docx"),
    "cong_van": os.path.join(BASE_DIR, "..", "02_Templates", "cong_van_template.docx")
}

def generate_document(req):

    template_path = template_map[req.document_type]

    doc = DocxTemplate(template_path)

    context = {
    "TIEU_DE": req.tieu_de,
    "NOI_DUNG": req.noi_dung,
    "NGUOI_KY": req.nguoi_ky,
    "NOI_NHAN": req.noi_nhan,
    "CAN_CU": req.can_cu,
    "DIEU_KHOAN": req.dieu_khoan,
    "PHONG_BAN": req.phong_ban or "",
    "SO_VAN_BAN": req.so_van_ban or ""
}

    doc.render(context)

    output_dir = os.path.join(BASE_DIR, "..", "04_Output")

    os.makedirs(output_dir, exist_ok=True)

    safe_title = re.sub(r'[\\/*?:"<>|]', "", req.tieu_de)
    safe_title = safe_title.replace(" ", "_")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = os.path.join(
        output_dir,
        f"{req.document_type}_{safe_title}_{timestamp}.docx"
    )

    doc.save(filename)

    return FileResponse(
        path=filename,
        filename=os.path.basename(filename),
        media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    )