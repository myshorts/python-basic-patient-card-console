import random

print("=== NHAP THONG TIN BENH NHAN ===")

name = input("Ho va ten: ")
gender = input("Gioi tinh: ")
birth_year = int(input("Nam sinh: "))
phone = input("So dien thoai: ")
email = input("Email: ")
symptoms = input("Trieu chung ban dau: ")
exam_cost = float(input("Chi phi kham: "))

patient_id = "BN" + str(birth_year) + str(random.randint(100, 999))

print("\n=== THE THONG TIN BENH NHAN ===")
print("Ma benh nhan:", patient_id)
print("Ho va ten:", name)
print("Gioi tinh:", gender)
print("Nam sinh:", birth_year)
print("So dien thoai:", phone)
print("Email:", email)
print("Trieu chung ban dau:", symptoms)
print("Chi phi kham:", exam_cost)

print("\n=== KIEU DU LIEU ===")
print("Ma benh nhan:", type(patient_id))
print("Ho va ten:", type(name))
print("Gioi tinh:", type(gender))
print("Nam sinh:", type(birth_year))
print("So dien thoai:", type(phone))
print("Email:", type(email))
print("Trieu chung ban dau:", type(symptoms))
print("Chi phi kham:", type(exam_cost))
