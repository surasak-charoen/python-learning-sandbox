# === STEP 1: ข้อมูลดิบ (List ของ Dict) ===
raw_orders = [
    {"id": "ORD01", "date": "2026-12-28", "price": "58500"},
    {"id": "ORD02", "date": "2026-12-28", "price": "invalid"},  # ข้อมูลเพี้ยน (แปลงเป็นตัวเลขไม่ได้)
    {"id": "ORD01", "date": "2026-12-28", "price": "58500"},    # ข้อมูลซ้ำ (Composite Key ชนกัน)
    {"id": "ORD03", "date": "2026-12-29", "price": "59000"},
]

# === STEP 2: ฟังก์ชันแปลงราคา (Function + try/except) ===
def parse_price(price_str):
    try:
        return float(price_str)
    except ValueError:
        return None  # ถ้าแปลงไม่ได้ ให้คืนค่า None แทนการทำให้โปรแกรมพัง

# === STEP 3: เตรียมตัวแปรเก็บสถานะ ===
seen_keys = set()    # เก็บ tuple (id, date) เพื่อเช็กซ้ำ
clean_orders = []    # เก็บข้อมูลที่สะอาดแล้ว
skipped_count = 0    # นับจำนวนแถวที่ถูกข้าม

# === STEP 4: วนลูปตรวจสอบทีละรายการ ===
for row in raw_orders:
    # 4.1 สร้าง Composite Key เป็น tuple เพื่อเอาไปเช็กใน set
    key = (row["id"], row["date"])
    if key in seen_keys:
        print(f"ข้าม {key}: ข้อมูลซ้ำ")
        skipped_count += 1
        continue

    # 4.2 เรียกฟังก์ชันแปลงราคา
    price_num = parse_price(row["price"])
    if price_num is None:
        print(f"ข้าม {key}: ราคา '{row['price']}' ไม่ใช่ตัวเลข")
        skipped_count += 1
        continue

    # 4.3 บันทึกข้อมูลที่ผ่านเงื่อนไขทั้งหมด
    seen_keys.add(key)
    clean_orders.append({
        "id": row["id"],
        "date": row["date"],
        "price": price_num,
    })

# === STEP 5: แสดงผลสรุป ===
print("\n--- สรุปผล ---")
print(f"ผ่านการตรวจสอบ: {len(clean_orders)} รายการ")
print(f"ถูกข้าม: {skipped_count} รายการ")
for order in clean_orders:
    print(order)    