import re
FIELDS=["client_full_name","client_short_name","client_type","client_inn","client_kpp","client_ogrn","client_ogrnip","client_legal_address","client_actual_address","client_postal_address","client_phone","client_email","client_bank_name","client_bik","client_account","client_corr_account","client_signatory_position","client_signatory_full_name","client_authority_basis"]

def parse_requisites(text:str)->dict:
    d={k:"" for k in FIELDS}
    m=re.search(r"ИНН\D*(\d{10,12})",text); d["client_inn"]=m.group(1) if m else ""
    m=re.search(r"КПП\D*(\d{9})",text); d["client_kpp"]=m.group(1) if m else ""
    m=re.search(r"ОГРН\D*(\d{13})",text); d["client_ogrn"]=m.group(1) if m else ""
    m=re.search(r"ОГРНИП\D*(\d{15})",text); d["client_ogrnip"]=m.group(1) if m else ""
    m=re.search(r"БИК\D*(\d{9})",text); d["client_bik"]=m.group(1) if m else ""
    emails=re.findall(r"[\w\.-]+@[\w\.-]+",text); d["client_email"]=emails[0] if emails else ""
    phones=re.findall(r"\+?\d[\d\s\-\(\)]{8,}",text); d["client_phone"]=phones[0] if phones else ""
    d["client_type"] = "ИП" if "индивидуальный предприниматель" in text.lower() or " ип " in text.lower() else "ООО"
    return d
