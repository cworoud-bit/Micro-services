# ---- Stage 1: Builder ----
FROM python:3.11-slim AS builder

WORKDIR /app

# إنشاء بيئة افتراضية لتثبيت المكتبات فيها
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# ---- Stage 2: Final Image ----
FROM python:3.11-slim

WORKDIR /app

# نسخ البيئة الافتراضية كاملة (التي تحتوي على uvicorn وكل المكتبات)
COPY --from=builder /opt/venv /opt/venv
# نسخ كود التطبيق
COPY --from=builder /app /app

# تحديث المسار ليعرف النظام مكان uvicorn داخل البيئة الافتراضية
ENV PATH="/opt/venv/bin:$PATH"

EXPOSE 8003

# التشغيل باستخدام python -m لضمان الوصول للمكتبة
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8003"]