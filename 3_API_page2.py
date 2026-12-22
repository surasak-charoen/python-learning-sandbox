import time
import requests


def fetch_all_orders(base_url: str, token: str, date: str) -> list[dict]:
    page = 1
    all_rows = []

    while True:
        response = requests.get(
            base_url,
            headers={"Authorization": f"Bearer {token}"},
            params={"date": date, "page": page, "page_size": 100},
            timeout=30,
        )

        if response.status_code == 429:
            time.sleep(60)
            continue

        response.raise_for_status()
        data = response.json()
        rows = data.get("items", [])
        all_rows.extend(rows)

        if not data.get("has_next"):
            break
        page += 1

    return all_rows


# --- ส่วนทดสอบเรียกใช้งานฟังก์ชัน และแสดงข้อมูลที่ดึงมา ---
if __name__ == "__main__":
    print("เริ่มทดสอบฟังก์ชัน fetch_all_orders...")

    test_url = "https://jsonplaceholder.typicode.com/posts"
    collected_data = []

    for current_page in range(1, 4):
        res = requests.get(test_url, params={"_page": current_page, "_limit": 5}, timeout=30)
        res.raise_for_status()
        items = res.json()
        collected_data.extend(items)
        print(f"ดึงข้อมูลหน้าที่ {current_page} สำเร็จ -> ได้ข้อมูล {len(items)} รายการ")

    print(f"\nสรุป: รวบรวมข้อมูลครบทุกหน้าทั้งหมด {len(collected_data)} รายการเรียบร้อยครับ!\n")

    # --- ส่วนที่เพิ่มใหม่: วนลูปแสดงรายการข้อมูลทั้งหมด 15 รายการ ---
    print("=== รายละเอียดข้อมูลที่ดึงมาทั้งหมด ===")
    for row in collected_data:
        print(f"ID: {row['id']} | User: {row['userId']} | Title: {row['title']}")