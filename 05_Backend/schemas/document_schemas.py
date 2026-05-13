from pydantic import BaseModel
from typing import List, Optional

class DocumentRequest(BaseModel):
    document_type: str

    tieu_de: str

    noi_dung: str

    nguoi_ky: str

    noi_nhan: str

    can_cu: Optional[List[str]] = []

    dieu_khoan: Optional[List[str]] = []

    phong_ban: Optional[str] = None

    so_van_ban: Optional[str] = None