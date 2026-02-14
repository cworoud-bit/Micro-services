from fastapi import FastAPI, UploadFile, File, Depends
from fastapi.middleware.cors import CORSMiddleware
import boto3
import os

app = FastAPI()

# إعداد CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# إعداد MinIO (Object Storage)
s3_client = boto3.client(
    's3',
    endpoint_url='http://minio:9000',
    aws_access_key_id='minio',
    aws_secret_access_key='minio123',
    region_name='us-east-1'
)

# المسار الذي يطلبه Nginx (إصلاح الـ 404)
@app.get("/courses")
async def get_courses():
    # هنا يمكنك لاحقاً جلب البيانات من PostgreSQL باستخدام SQLAlchemy
    return {"courses": ["Mathématiques", "Physique", "Informatique"]}

# مسار رفع الملفات (يحتاج python-multipart)
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        s3_client.upload_fileobj(
            file.file,
            "cours-media",  # اسم الـ Bucket في MinIO
            file.filename
        )
        return {"status": "Succès", "url": f"http://localhost:9000/cours-media/{file.filename}"}
    except Exception as e:
        return {"status": "Erreur", "details": str(e)}