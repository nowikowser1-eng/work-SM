from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    password_hash: str
    role: str

class CompanySettings(SQLModel, table=True):
    id: Optional[int] = Field(default=1, primary_key=True)
    full_name: str = ""
    short_name: str = ""
    inn: str = ""
    kpp: str = ""
    ogrn: str = ""
    legal_address: str = ""
    bank_name: str = ""
    bik: str = ""
    account: str = ""
    corr_account: str = ""
    signatory_position: str = ""
    signatory_full_name: str = ""
    authority_basis: str = ""
    default_city: str = "Москва"

class TemplateVersion(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    contract_type: str
    file_path: str
    version: int
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ClientCard(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_by: int
    source_file: str = ""
    raw_text: str = ""
    data_json: str = "{}"
    confirmed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Contract(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    client_card_id: int
    created_by: int
    contract_type: str
    contract_number: str
    contract_date: str
    status: str = "draft"
    generated_path: str = ""
    template_version_id: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
