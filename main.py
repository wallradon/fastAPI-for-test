from datetime import datetime, timedelta
import random
from fastapi import FastAPI, Query

app = FastAPI(title="Mock Crowd & Time API")


def generate_mock_entry(base_time: datetime | None = None) -> dict:
    # สุ่มเวลา (เช่น สุ่มย้อนหลังหรือล่วงหน้าภายใน 12 ชั่วโมงจากเวลาปัจจุบัน)
    now = base_time or datetime.now()
    offset_minutes = random.randint(-720, 720)
    sampled_time = now + timedelta(minutes=offset_minutes)

    # สุ่มจำนวนคน
    people_count = random.randint(0, 150)

    return {
        "timestamp": sampled_time.isoformat(),
        "time": sampled_time.strftime("%H:%M:%S"),
        "people_count": people_count,
    }


@app.get("/")
def root():
    return {
        "message": "Mock API is running",
        "endpoints": ["/api/mock", "/api/mock/batch?count=5"],
    }


@app.get("/api/mock")
def get_single_mock():
    return generate_mock_entry()


@app.get("/api/mock/batch")
def get_batch_mock(count: int = Query(default=5, ge=1, le=100)):
    return {
        "count": count,
        "data": [generate_mock_entry() for _ in range(count)],
    }