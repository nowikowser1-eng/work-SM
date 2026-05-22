# Установка и запуск
1. Python 3.11+
2. Установить зависимости: `pip install -r requirements.txt`
3. Для OCR нужен tesseract в системе (`tesseract-ocr`, языки `rus`, `eng`).
4. Запустить: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
