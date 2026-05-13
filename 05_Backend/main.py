from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from docxtpl import DocxTemplate
from datetime import datetime
import uuid
import os

app = FastAPI()

class DocumentRequest(BaseModel):
    document_type: str
    tieu_de: str
    noi_dung: str
    nguoi_ky: str
    noi_nhan: str

@app.post("/generate-doc")
def generate_doc(req: DocumentRequest):

    template_map = {
        "quyet_dinh": "../02_Templates/quyet_dinh_template.docx",
        "cong_van": "../02_Templates/cong_van_template.docx",
        "thong_bao": "../02_Templates/thong_bao_template.docx",
        "bao_cao": "../02_Templates/bao_cao_template.docx"
    }

    template_path = template_map[req.document_type]

    doc = DocxTemplate(template_path)

    context = {
        "TIEU_DE": req.tieu_de,
        "DON_VI": "VĂN PHÒNG",
        "viettat_donvi": "VP",
        "Trich_yeu": "Về việc vận hành thử nghiệm AI văn thư soạn thảo",
        "Kinh_gui": "Ông Chủ tịch Hội đồng Quản trị Tổng Công ty",
        "Noi_dung": "Loremvbíuvskjdbrvseklrgvẻgeilrgv",
        "Nguoi_1": "Huỳnh Quốc Việt",
        "CHUCVU_1": "NGƯỜI BÁO CÁO",
        "Nguoi_2": "Phạm Đình Thành",
        "CHUCVU_2": "PHÓ TỔNG GIÁM ĐỐC THƯỜNG TRỰC"
    }

    doc.render(context)

    os.makedirs("../04_Output", exist_ok=True)

    

    safe_title = req.tieu_de.replace(" ", "_")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"../04_Output/{req.document_type}_{safe_title}_{timestamp}.docx"

    doc.save(filename)

    return FileResponse(
    path=filename,
    filename=os.path.basename(filename),
    media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
)