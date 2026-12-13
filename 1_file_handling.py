import csv
from pathlib import Path

# กำหนดตำแหน่งโฟลเดอร์ปัจจุบันที่ไฟล์ .py นี้วางอยู่ (ป้องกันปัญหาหาไฟล์ไม่เจอ)
BASE_DIR = Path(__file__).parent
txt_file = BASE_DIR / "sample_log.txt"
csv_file = BASE_DIR / "sample_orders.csv"

print("=== 1. การเขียนไฟล์ข้อความใหม่ (Mode 'w' = Write / เขียนทับของเดิม) ===")
# ใช้คำสั่ง with open(...) เป็นมาตรฐานมืออาชีพ เพราะระบบจะปิดไฟล์ให้อัตโนมัติเมื่อจบงาน
with open(txt_file, mode="w", encoding="utf-8") as f:
    f.write("2026-12-13 10:00:00 | INFO | เริ่มต้นระบบดึงข้อมูล\n")
    f.write("2026-12-13 10:05:00 | INFO | เชื่อมต่อฐานข้อมูลสำเร็จ\n")
print(f"สร้างไฟล์เรียบร้อย: {txt_file.name}")


print("\n=== 2. การเขียนข้อมูลเพิ่มต่อท้ายไฟล์เดิม (Mode 'a' = Append) ===")
with open(txt_file, mode="a", encoding="utf-8") as f:
    f.write("2026-12-13 10:10:00 | WARNING | พบข้อมูลราคาติดลบ 1 รายการ\n")
print("เพิ่มข้อความต่อท้ายไฟล์เดิมเรียบร้อย")


print("\n=== 3. การอ่านข้อมูลจากไฟล์ (Mode 'r' = Read) ===")
with open(txt_file, mode="r", encoding="utf-8") as f:
    # วิธีที่ 1: อ่านรวดเดียวทั้งหมด
    # content = f.read()

    # วิธีที่ 2: วนลูปอ่านทีละบรรทัด (ประหยัดแรม เหมาะกับไฟล์ใหญ่ในงาน Data)
    for line_number, line in enumerate(f, start=1):
        # .strip() ใช้ตัดเครื่องหมายขึ้นบรรทัดใหม่ (\n) ท้ายข้อความทิ้ง
        print(f"บรรทัดที่ {line_number}: {line.strip()}")


print("\n=== 4. การเขียนและอ่านไฟล์ CSV (พื้นฐานสำคัญของสาย Data Engineer) ===")
# เตรียมข้อมูลจำลอง (List of Dictionaries)
orders_data = [
    {"order_id": "ORD001", "item": "Keyboard", "price": 1200},
    {"order_id": "ORD002", "item": "Mouse", "price": 500},
    {"order_id": "ORD003", "item": "Monitor", "price": 4500},
]

# เขียนลงไฟล์ CSV (newline="" ป้องกันไม่ให้เกิดบรรทัดว่างแทรกใน Windows)
with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
    headers = ["order_id", "item", "price"]
    writer = csv.DictWriter(f, fieldnames=headers)

    writer.writeheader()  # เขียนแถวหัวตาราง
    writer.writerows(orders_data)  # เขียนข้อมูลทั้งหมดลงตาราง
print(f"สร้างไฟล์ CSV เรียบร้อย: {csv_file.name}")

# อ่านไฟล์ CSV กลับมาใช้งานทีละแถว (แต่ละแถวจะกลายเป็น Dictionary ทันที!)
print("ผลลัพธ์จากการอ่านไฟล์ CSV:")
with open(csv_file, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"รหัส: {row['order_id']} | สินค้า: {row['item']} | ราคา: {row['price']} บาท")