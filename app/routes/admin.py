from fastapi import APIRouter, UploadFile, File, Form
from sqlmodel import Session, select
from app.db import engine
from app.models import CompanySettings, TemplateVersion
from pathlib import Path

router=APIRouter(prefix='/admin', tags=['admin'])

@router.get('/company')
def get_company():
    with Session(engine) as s:
        cs=s.get(CompanySettings,1)
        if not cs:
            cs=CompanySettings(id=1); s.add(cs); s.commit(); s.refresh(cs)
        return cs

@router.post('/company')
def save_company(payload: dict):
    with Session(engine) as s:
        cs=s.get(CompanySettings,1) or CompanySettings(id=1)
        for k,v in payload.items():
            if hasattr(cs,k): setattr(cs,k,v)
        s.add(cs); s.commit(); s.refresh(cs)
        return cs

@router.post('/template/upload')
def upload_template(contract_type:str=Form(...), file: UploadFile=File(...)):
    Path('app/uploads/templates').mkdir(parents=True, exist_ok=True)
    with Session(engine) as s:
        last=s.exec(select(TemplateVersion).where(TemplateVersion.contract_type==contract_type).order_by(TemplateVersion.version.desc())).first()
        ver=(last.version+1 if last else 1)
        path=f"app/uploads/templates/{contract_type}_v{ver}.docx"
        Path(path).write_bytes(file.file.read())
        tv=TemplateVersion(contract_type=contract_type,file_path=path,version=ver)
        s.add(tv); s.commit(); s.refresh(tv)
        return tv
