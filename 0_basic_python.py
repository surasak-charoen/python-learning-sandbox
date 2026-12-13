# 1. List (ลิสต์): ใช้วงเล็บก้ามปู [] -> เก็บข้อมูลเรียงลำดับ แก้ไขเพิ่ม-ลบได้ ซ้ำได้
my_list = [1, 2, 3]

# 2. Tuple (ทูเพิล): ใช้วงเล็บโค้ง () -> เหมือน List แต่ "แก้ไขค่าไม่ได้" (Immutable)
my_tuple = (1, 2, 3)

# 3. Set (เซต): ใช้วงเล็บปีกกา {} -> ไม่เรียงลำดับ และ "ตัดค่าซ้ำออกให้อัตโนมัติ"
my_set = {1, 2, 3}

# 4. Dictionary (ดิกชันนารี): ใช้วงเล็บปีกกา {} แบบมี "Key: Value" คั่นด้วยโคลอน
my_dict = {"a": 1, "b": 2, "c": 3}

# แสดงผลและเช็กชนิดข้อมูลด้วย type()
print(my_list, type(my_list))
print(my_tuple, type(my_tuple))
print(my_set, type(my_set))
print(my_dict, type(my_dict))
print("\n" + "="*40)
print("--- ส่วนที่ 2: การวนลูป (for) และเงื่อนไข (if-elif-else) ---")

# 5. การใช้ for loop ร่วมกับ if / elif / else และ continue / break
scores = [85, 42, -99, 73, 95, 999, 60]

for s in scores:
    # continue = ข้ามรอบนี้ไปเลย (ไม่ทำคำสั่งด้านล่าง) แล้วขึ้นรอบใหม่
    if s < 0:
        print(f"คะแนน {s} -> ข้อมูลผิดปกติ (ข้าม)")
        continue

    # break = หยุดออกจากลูปทันที (เลิกทำรอบที่เหลือทั้งหมด)
    if s == 999:
        print(f"เจอรหัสหยุดทำงาน ({s}) -> หยุดตรวจทันที!")
        break

    # if / elif / else = ตรวจสอบเงื่อนไขตามลำดับ
    if s >= 80:
        grade = "A"
    elif s >= 70:
        grade = "B"
    elif s >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"คะแนน {s} -> ได้เกรด {grade}")


print("\n" + "="*40)
print("--- ส่วนที่ 3: การดึงข้อมูลจาก List และ Dictionary ---")

# 6. การเข้าถึงข้อมูลใน my_list และ my_dict (จากด้านบน)
print("ตัวแรกของ my_list (Index 0):", my_list[0])
print("ค่าของ key 'b' ใน my_dict:", my_dict["b"])

# วนลูปอ่านทั้ง Key และ Value จาก Dictionary พร้อมกัน (ใช้บ่อยมาก)
for k, v in my_dict.items():
    print(f"Key: {k} มีค่า Value: {v}")

print("\n" + "="*40)
print("--- ส่วนที่ 4: รับค่าจาก User วนลูปด้วย while True ---")

# while True = วนซ้ำไปเรื่อยๆ ไม่รู้จบ จนกว่าจะเจอคำสั่ง break
while True:
    # 1. รับค่าจากคีย์บอร์ด (ค่าที่ได้จาก input() จะเป็นข้อความ String เสมอ)
    user_input = input("กรอกคะแนน (หรือพิมพ์ 999 เพื่อจบโปรแกรม): ")

    # 2. แปลงข้อความ (String) ให้เป็นตัวเลขจำนวนเต็ม (Integer)
    s = int(user_input)

    # 3. ใช้ชุดเงื่อนไขเดิมเป๊ะ!
    if s < 0:
        print(f"คะแนน {s} -> ข้อมูลผิดปกติ (กรุณากรอกใหม่)")
        continue

    if s == 999:
        print(f"เจอรหัสหยุดทำงาน ({s}) -> จบโปรแกรม!")
        break

    if s >= 80:
        grade = "A"
    elif s >= 70:
        grade = "B"
    elif s >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"คะแนน {s} -> ได้เกรด {grade}\n")
print("\n" + "="*40)
print("--- ส่วนที่ 5: ชนิดข้อมูลพื้นฐานทั้งหมด (Data Types) และการแปลงชนิดข้อมูล (Type Conversion) ---")

# 7. ชนิดข้อมูลพื้นฐานหลัก (Basic Data Types)
v_int = 100                  # Integer: จำนวนเต็ม
v_float = 99.75              # Float: ทศนิยม
v_str = "Python 3.14"        # String: ข้อความ
v_bool = True                # Boolean: ค่าความจริง (True / False)
v_none = None                # NoneType: ค่าว่าง / ยังไม่มีข้อมูล (คล้าย NULL ใน SQL)

print("1. int   :", v_int, type(v_int))
print("2. float :", v_float, type(v_float))
print("3. str   :", v_str, type(v_str))
print("4. bool  :", v_bool, type(v_bool))
print("5. None  :", v_none, type(v_none))

print("\n--- การแปลงชนิดข้อมูล (Type Conversion / Casting) ---")

# 8.1 แปลงข้อความ (str) <-> ตัวเลข (int, float)
price_text = "1500"
tax_text = "105.50"

price_num = int(price_text)        # แปลง str -> int
tax_num = float(tax_text)          # แปลง str -> float
total = price_num + tax_num
print(f"แปลงข้อความเป็นตัวเลขคำนวณ: {total} -> {type(total)}")

# แปลงตัวเลขกลับเป็นข้อความ เพื่อนำไปต่อกับ String อื่น
receipt = "ยอดรวมสุทธิ: " + str(total) + " บาท"
print(receipt, type(receipt))

# 8.2 แปลงทศนิยม (float) -> จำนวนเต็ม (int)
# *ข้อควรระวัง: int() จะ "ตัดเศษทศนิยมทิ้งทันที" ไม่ได้ปัดเศษขึ้น!
print("int(99.99) ได้ค่า:", int(99.99))  # ได้ 99

# 8.3 แปลงค่าต่างๆ -> Boolean (bool) (ใช้บ่อยเวลาเช็กข้อมูลว่าง)
print("bool(1)      :", bool(1))       # True
print("bool(0)      :", bool(0))       # False
print("bool('Hello'):", bool("Hello")) # True (ข้อความไม่ว่าง)
print("bool('')     :", bool(""))      # False (ข้อความว่าง)
print("bool([])     :", bool([]))      # False (List ว่าง)
print("bool(None)   :", bool(None))    # False (ค่าว่าง)

# 8.4 แปลงข้ามชนิด Collection (เทคนิคลบข้อมูลซ้ำใน List ด้วย Set)
raw_ids = [101, 102, 102, 103, 101, 104]
unique_ids = list(set(raw_ids))  # แปลง list -> set (ตัดซ้ำ) -> กลับมาเป็น list
print("ก่อนตัดซ้ำ (list):", raw_ids)
print("หลังตัดซ้ำ (list):", unique_ids, type(unique_ids))

# แปลง list -> tuple เพื่อล็อกข้อมูลไม่ให้ถูกแก้ไขภายหลัง
locked_ids = tuple(unique_ids)
print("ล็อกข้อมูล (tuple):", locked_ids, type(locked_ids))    