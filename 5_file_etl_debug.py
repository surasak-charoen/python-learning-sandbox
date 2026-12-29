import csv
from pathlib import Path

# === STEP 1: กำหนดตำแหน่งไฟล์ Input / Output (ใช้ชื่อใหม่ไม่ชนของเดิม) ===
BASE_DIR = Path(__file__).parent
input_file = BASE_DIR / "raw_orders_debug.csv"
output_file = BASE_DIR / "clean_orders_debug.csv"
log_file = BASE_DIR / "etl_debug.log"

# === STEP 2: ฟังก์ชันแปลงราคา ===
def parse_price(price_str):
    try:
        return float(price_str)
    except ValueError:
        return None

# === STEP 3: เตรียมกล่องเก็บสถานะ ===
seen_ids = set()
clean_orders = []
skipped_count = 0

# === STEP 4: อ่านไฟล์ CSV (Extract) + แปลงข้อมูล (Transform) ===
with open(input_file, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        order_id = row["order_id"]

        # เช็กข้อมูลซ้ำ
        if order_id in seen_ids:
            skipped_count += 1
            continue

        # แปลงราคาเป็นตัวเลข
        price_num = parse_price(row["price"])
        if price_num is None:
            skipped_count += 1
            continue

        seen_ids.add(order_id)
        clean_orders.append({
            "order_id": order_id,
            "item": row["item"],
            "price": price_num,
        })

# === STEP 5: เขียนไฟล์ผลลัพธ์ (Load) และบันทึก Log ===
with open(output_file, mode="w", newline="", encoding="utf-8") as f:
    headers = ["order_id", "item", "price"]
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(clean_orders)

with open(log_file, mode="a", encoding="utf-8") as f:
    f.write(f"ผ่าน: {len(clean_orders)} | ข้าม: {skipped_count}\n")

print(f"เสร็จเรียบร้อย! บันทึกไว้ที่ {output_file.name}")
print(f"ผ่าน: {len(clean_orders)} รายการ | ถูกข้าม: {skipped_count} รายการ")