from app.services.validation import validate_client

def test_ip_validation_ok():
    data={"client_type":"ИП","client_inn":"123456789012","client_ogrnip":"123456789012345"}
    assert validate_client(data)==[]

def test_ooo_validation_fail():
    data={"client_type":"ООО","client_inn":"123","client_kpp":"1","client_ogrn":"1"}
    assert len(validate_client(data))>=3
