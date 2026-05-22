# Contract Builder MVP

Веб-приложение для автоматического формирования договоров (поставка/агентский) на основе карточки клиента и DOCX-шаблонов.

## Что реализовано
- Авторизация (admin/manager).
- Загрузка карточки (PDF, DOCX, XLSX, JPG/PNG) или ввод текста.
- Извлечение текста + OCR для изображений.
- Базовый парсинг реквизитов и ручное подтверждение.
- Валидация обязательных реквизитов по типу контрагента.
- Управление реквизитами нашей компании.
- Версионирование шаблонов DOCX.
- Генерация договоров поставки и агентского договора.
- Проверка оставшихся `{{...}}` переменных после генерации.

## Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

Тестовые пользователи:
- `admin` / `admin123`
- `manager` / `manager123`

## Структура
- `app/routes` — API (auth/admin/contracts)
- `app/services` — extraction/parser/validation/docx
- `app/models.py` — SQLModel-схема
- `docs/` — инструкции и SQL-схема
