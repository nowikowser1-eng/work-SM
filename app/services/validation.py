import re

def is_email(v:str)->bool: return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", v or ""))
def is_digits(v:str,n:int)->bool: return bool(re.match(rf"^\d{{{n}}}$", v or ""))

def validate_client(data: dict) -> list[str]:
    e=[]
    typ=data.get("client_type","")
    inn=data.get("client_inn","")
    if typ=="ИП":
        if not is_digits(inn,12): e.append("ИНН ИП: 12 цифр")
        if not is_digits(data.get("client_ogrnip",""),15): e.append("ОГРНИП: 15 цифр")
    else:
        if not is_digits(inn,10): e.append("ИНН юрлица: 10 цифр")
        if not is_digits(data.get("client_kpp",""),9): e.append("КПП: 9 цифр")
        if not is_digits(data.get("client_ogrn",""),13): e.append("ОГРН: 13 цифр")
    if data.get("client_email") and not is_email(data["client_email"]): e.append("Некорректный email")
    for f in ("client_bik",):
        if data.get(f) and not is_digits(data[f],9): e.append("БИК: 9 цифр")
    for f in ("client_account","client_corr_account"):
        if data.get(f) and not is_digits(data[f],20): e.append("Счет: 20 цифр")
    return e
