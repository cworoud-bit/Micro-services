# ---- المرحلة الأولى: البناء ----
FROM python:3.11-slim AS builder

# تثبيت الأدوات اللازمة لبناء المكتبات البرمجية
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# إنشاء بيئة افتراضية وتثبيت المكتبات داخلها
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- المرحلة الثانية: الصورة النهائية ----
FROM python:3.11-slim

WORKDIR /app

# نسخ البيئة الافتراضية كاملة بمكتباتها (بما فيها uvicorn و transformers)
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# نسخ كود التطبيق
COPY . .

EXPOSE 8004

# التشغيل باستخدام uvicorn الموجود داخل البيئة الافتراضية
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8004"]