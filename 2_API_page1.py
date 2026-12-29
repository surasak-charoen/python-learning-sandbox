import os
import requests

# ใช้ API ฟรีสำหรับทดสอบดึงข้อมูลรายการโพสต์ (ไม่ต้องใช้ Token)
url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Accept": "application/json",
}

# ลองกรองข้อมูลเฉพาะของผู้ใช้รหัส 1 (userId = 1)
params = {
    "userId": 1,
}

# 1. ส่งคำขอ GET ไปยัง API ปลายทาง
response = requests.get(url, headers=headers, params=params, timeout=30)

# 2. ตรวจสอบว่าเชื่อมต่อสำเร็จไหม (ถ้าไม่ Error โค้ดจะทำงานต่อ)
response.raise_for_status()

# 3. แปลงข้อมูล JSON ที่ได้กลับมาเป็น List ของ Python
payload = response.json()
print(f"Type of payload: {type(payload)}")

# 4. ลองแสดงผลลัพธ์ออกทางหน้าจอ Terminal
print(f"ดึงข้อมูลสำเร็จ! พบข้อมูลทั้งหมด {len(payload)} รายการ\n")

for item in payload[:3]:  # แสดงตัวอย่าง 3 รายการแรก
    print(f"รหัสโพสต์ (ID): {item['id']}")
    print(f"หัวข้อ (Title): {item['title']}")
    print("-" * 40)