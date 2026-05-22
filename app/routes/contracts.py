import json
from datetime import datetime
from pathlib import Path
from fastapi import APIRouter, File, Form, UploadFile, HTTPException
from sqlmodel import Session, select
from app.db import engine
from app.models import ClientCard, Contract, CompanySettings, TemplateVersion
from app.services.extract import extract_text
from app.services.parser import parse_requisites
from app.services.validation import validate_client
from app.services.docgen import render_docx

router=APIRouter(prefix='/contracts', tags=['contracts'])

@router.post('/recognize')
def recognize(user_id:int=Form(...), file:UploadFile=File(None), text:str=Form(default="")):
    if not file and not text: raise HTTPException(400,'Передайте файл или текст')
    raw=text
    file_path=""
    if file:
        Path('app/uploads/cards').mkdir(parents=True, exist_ok=True)
        file_path=f"app/uploads/cards/{datetime.utcnow().timestamp()}_{file.filename}"
        Path(file_path).write_bytes(file.file.read())
        raw=extract_text(file_path)
    data=parse_requisites(raw)
    with Session(engine) as s:
        cc=ClientCard(created_by=user_id,source_file=file_path,raw_text=raw,data_json=json.dumps(data,ensure_ascii=False))
        s.add(cc); s.commit(); s.refresh(cc)
        return {"card_id":cc.id,"data":data}

@router.post('/confirm/{card_id}')
def confirm(card_id:int, payload:dict):
    with Session(engine) as s:
        cc=s.get(ClientCard,card_id)
        if not cc: raise HTTPException(404,'Card not found')
        errs=validate_client(payload)
        if errs: return {"ok":False,"errors":errs}
        cc.data_json=json.dumps(payload,ensure_ascii=False)
        cc.confirmed=True
        s.add(cc); s.commit()
        return {"ok":True}

@router.post('/generate/{card_id}')
def generate(card_id:int, payload:dict):
    with Session(engine) as s:
        cc=s.get(ClientCard,card_id)
        if not cc or not cc.confirmed: raise HTTPException(400,'Карточка не подтверждена')
        ct=payload['contract_type']
        tv=s.exec(select(TemplateVersion).where(TemplateVersion.contract_type==ct).order_by(TemplateVersion.version.desc())).first()
        if not tv: raise HTTPException(400,'Шаблон не загружен')
        year=datetime.utcnow().year
        prefix='ДП' if ct=='supply' else 'АД'
        count=len(s.exec(select(Contract).where(Contract.contract_type==ct)).all())+1
        number=payload.get('contract_number') or f"{prefix}-{count:03d}/{year}"
        cdate=payload.get('contract_date') or datetime.utcnow().strftime('%d.%m.%Y')
        city=payload.get('contract_city') or (s.get(CompanySettings,1).default_city if s.get(CompanySettings,1) else 'Москва')
        context={**json.loads(cc.data_json), **payload, 'contract_number':number, 'contract_date':cdate, 'contract_city':city}
        Path('app/generated').mkdir(parents=True, exist_ok=True)
        out=f"app/generated/{ct}_{card_id}_{count}.docx"
        leftovers=render_docx(tv.file_path,out,context)
        status='formed' if not leftovers else 'error'
        rec=Contract(client_card_id=card_id, created_by=payload['user_id'], contract_type=ct, contract_number=number, contract_date=cdate, status=status, generated_path=out, template_version_id=tv.id)
        s.add(rec); s.commit(); s.refresh(rec)
        return {"contract_id":rec.id,"path":out,"status":status,"leftovers":leftovers}
