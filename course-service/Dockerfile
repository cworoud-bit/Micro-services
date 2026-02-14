FROM python:3.11-slim

WORKDIR /app

# تثبيت مكتبات النظام الأساسية قبل تثبيت Python packages
RUN apt-get update && apt-get install -y build-essential libpq-dev

COPY requirements.txt .

# تثبيت المكتبات من requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8001

# تشغيل Uvicorn

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
