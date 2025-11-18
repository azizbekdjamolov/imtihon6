#1.Students nomli bo’sh dict yaratilsin. While True orqali shu dictga element qo’shish, elementni chiqarish, elementni yangilash va elementni o’chirish buyruqlari bo’lsin. Ya’ni whileni ichida savol nomli o’zgaruvchi inputda son qabul qiladi.
Students = {}
while True:
    savol = int(input("""
1. Student qo'shish
2. Studentlarni chiqarish
3. Studentni yangilash
4. Studentni o'chirish

Buyruqlardan birini tanlang: """))

    if savol==1:
        student_id=input("Student ID: ")
        name=input("Ism: ")
        Students[student_id] = name
        print("Student qo'shildi.")

    elif savol==2:
        if Students:
            for student_id, name in Students.items():
                print(f"ID: {student_id}, Ism: {name}")
        else:
            print("Hech qanday student yo'q.")

    elif savol==3:
        student_id=input("Student ID: ")
        if student_id in Students:
            new_name=input("Yangi ism: ")
            Students[student_id]=new_name
            print("Student yangilandi.")
        else:
            print("Bunday student topilmadi.")

    elif savol==4:
        student_id=input("Student ID: ")
        if student_id in Students:
            del Students[student_id]
            print("Student o'chirildi.")
        else:
            print("Bunday student topilmadi.")

    else:
        print("Noto'g'ri tanlov. 1-4 orasida raqam kiriting.")
