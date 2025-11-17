# FastAPI Database Service 🚀

## 📋 ภาพรวม
Backend service ด้วย FastAPI สำหรับดึงข้อมูลจาก PostgreSQL Database พร้อม automatic API documentation และ type validation

## ✨ คุณสมบัติ
- ⚡ **FastAPI** - Modern, fast web framework
- 🗄️ **PostgreSQL** - Database with connection pooling
- 📝 **Pydantic** - Data validation และ type checking
- 📚 **Auto Documentation** - Swagger UI และ ReDoc
- 🔒 **Type Safety** - Full type hints support
- 🎯 **RESTful API** - Standard REST endpoints
- 📊 **Schema API** - Database schema introspection

## 🚀 การติดตั้งและใช้งาน

### 1. สร้าง Virtual Environment
```powershell
cd backend_fast
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. ติดตั้ง Dependencies
```powershell
pip install -r requirements.txt
```

### 3. ตั้งค่า Database
แก้ไขไฟล์ `.env`:
```env
DB_HOST=localhost
DB_USER=postgres
DB_PASSWORD=your_password
DB_NAME=your_database
DB_PORT=5432
PORT=8000
```

### 4. รันเซิร์ฟเวอร์
```powershell
# วิธีที่ 1: รันด้วย Python
python main.py

# วิธีที่ 2: รันด้วย Uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## 📡 API Endpoints

### 📊 ข้อมูล (Data)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/data` | ดึงข้อมูลทั้งหมดจากทุกตาราง |
| GET | `/api/data/{table}` | ดึงข้อมูลจากตารางที่ระบุ |
| GET | `/api/data/{table}/{id}` | ดึงข้อมูลเฉพาะ ID |

### 📋 ตาราง (Tables)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tables` | ดึงรายชื่อตารางทั้งหมด |

### 🔍 Schema
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/schema` | ดึง schema ของ database ทั้งหมด |
| GET | `/api/schema/{table}` | ดึง schema ของตารางที่ระบุ |

### 📚 Documentation & Health
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | หน้าแรก |
| GET | `/api` | API Documentation |
| GET | `/docs` | Swagger UI (Interactive API docs) |
| GET | `/redoc` | ReDoc (Alternative API docs) |
| GET | `/health` | Health check |

## 📁 โครงสร้างโปรเจ็กต์

```
backend_fast/
├── config/
│   ├── __init__.py
│   ├── settings.py          # Application settings
│   └── database.py          # PostgreSQL connection pool
├── models/
│   ├── __init__.py
│   └── database_repository.py  # Database queries
├── schemas/
│   ├── __init__.py
│   └── api_schemas.py       # Pydantic models
├── services/
│   ├── __init__.py
│   └── database_service.py  # Business logic
├── routes/
│   ├── __init__.py
│   └── api_routes.py        # API endpoints
├── main.py                  # FastAPI application
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
├── .env.example            # Example environment file
└── README.md
```

## 🎯 Response Format

### Success Response
```json
{
  "success": true,
  "message": "ดึงข้อมูลสำเร็จ",
  "timestamp": "2025-11-15T12:00:00",
  "data": {
    "table_name": [
      {"id": 1, "name": "example"}
    ]
  },
  "meta": {
    "count": 1,
    "version": "1.0.0"
  }
}
```

### Error Response
```json
{
  "success": false,
  "message": "ไม่พบตาราง: users",
  "timestamp": "2025-11-15T12:00:00",
  "error": {
    "code": "NOT_FOUND",
    "detail": "Table users does not exist"
  },
  "meta": {
    "count": 0,
    "version": "1.0.0"
  }
}
```

## 🧪 ตัวอย่างการใช้งาน

### ดึงข้อมูลทั้งหมด
```bash
curl http://localhost:8000/api/data
```

### ดึงข้อมูลจากตาราง users
```bash
curl http://localhost:8000/api/data/users
```

### ดึง schema ของ database
```bash
curl http://localhost:8000/api/schema
```

### ดูเอกสาร API แบบ Interactive
เปิดเบราว์เซอร์: `http://localhost:8000/docs`

## 🔧 คุณสมบัติเพิ่มเติม

### ✅ Connection Pooling
- ใช้ `psycopg2.pool.SimpleConnectionPool`
- จัดการ connections อัตโนมัติ
- เพิ่มประสิทธิภาพการทำงาน

### ✅ Type Safety
- Pydantic models สำหรับ validation
- Type hints ทุกที่
- Auto-completion ใน IDE

### ✅ Error Handling
- Custom exception handlers
- User-friendly error messages
- Detailed logging

### ✅ Auto Documentation
- OpenAPI (Swagger) specification
- Interactive API testing
- Schema visualization

## 📦 Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **psycopg2-binary** - PostgreSQL adapter
- **python-dotenv** - Environment variables
- **pydantic** - Data validation
- **pydantic-settings** - Settings management

## 🛡️ Security Features

- ✅ SQL Injection protection
- ✅ CORS middleware
- ✅ Environment variables
- ✅ Input validation
- ✅ Type checking

## 🚀 Production Deployment

```powershell
# ตั้งค่า environment
$env:RELOAD="False"

# รันด้วย Gunicorn (Linux/Mac) หรือ Uvicorn workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📝 หมายเหตุ

- ใช้ **FastAPI** สำหรับ performance สูง
- รองรับ **async/await** 
- **Auto-reload** ในโหมด development
- **Type hints** และ **validation** แบบอัตโนมัติ
- **Interactive documentation** พร้อมใช้งาน
- **Production-ready** พร้อม deploy

## 🆚 เปรียบเทียบกับ Express.js

| Feature | FastAPI | Express.js |
|---------|---------|-----------|
| Language | Python | JavaScript |
| Performance | ⚡ Very Fast | 🚀 Fast |
| Type Safety | ✅ Built-in | ⚠️ TypeScript needed |
| Auto Docs | ✅ Yes | ❌ Manual |
| Async Support | ✅ Native | ✅ Yes |
| Validation | ✅ Built-in | ❌ Manual |

---

สร้างด้วย ❤️ โดยใช้ FastAPI และ PostgreSQL

