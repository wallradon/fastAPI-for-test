# คู่มืออธิบาย Endpoints ของ Mock API

**Base URL:** `https://fastapi-for-test.onrender.com`

---

## 1. ภาพรวม Endpoints ทั้งหมด

| Method | Path | หน้าตาที่เรียกใช้จริง | หน้าที่หลัก |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | `https://fastapi-for-test.onrender.com/` | เช็กว่าเซิร์ฟเวอร์ทำงานอยู่และดูรายการ endpoint |
| `GET` | `/api/mock` | `https://fastapi-for-test.onrender.com/api/mock` | สุ่มข้อมูลเวลาและจำนวนคน **1 ชุด** |
| `GET` | `/api/mock/batch` | `https://fastapi-for-test.onrender.com/api/mock/batch?count=5` | สุ่มข้อมูลเวลาและจำนวนคน **หลายชุด** ตามจำนวนที่ระบุ |
| `GET` | `/docs` | `https://fastapi-for-test.onrender.com/docs` | หน้าเอกสารแบบโต้ตอบ (Swagger UI) สำหรับกดลองเรียก API |

---

## 2. รายละเอียดแต่ละ Endpoint

### 2.1 `GET /` — เช็กสถานะเริ่มต้น (Root)
ใช้ตรวจสอบว่าแอปขึ้นออนไลน์และตอบสนองได้ปกติหรือไม่

* **URL:** `https://fastapi-for-test.onrender.com/`
* **Parameters:** ไม่มี
* **ตัวอย่าง Response (`200 OK`):**
```json
{
  "message": "Mock API is running",
  "endpoints": [
    "/api/mock",
    "/api/mock/batch?count=5"
  ]
}