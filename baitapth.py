# Tên bệnh nhân
# Giới tính
#  Năm sinh
#Số điện thoại
#Email
#Triệu chứng ban đầu
#Chi phí khám

patient_name = input('Nhập tên bệnh nhân: ');
gender = input('Nhập giới tính bệnh nhân: ');
patient_date = int(input('Nhập nawm bệnh nhân: '));
patient_phone_number = input('Nhập sdt bệnh nhân: ');
patient_email = input('Nhập email bệnh nhân: ');
patient_symptom = input('Nhập bệnh bệnh nhân: ');
price = float(input('Nhập chi phí: '));

import random 
id = 'BN' + str(patient_date) + str(random.randint(1,1000))

print("Tên bệnh nhân: ",type(patient_name))
print("Giới tính: ",type(gender))
print("Năm sinh: ",type(patient_date))
print("Số điện thoại: ",type(patient_phone_number))
print("Email: ",type(patient_email))
print("Triệu chứng: ",type(patient_symptom))
print("Chi phí khám: ",type(price))

print("\n Thẻ bệnh nhân\n")
print("Mã bệnh nhân :", id)
print("Tên bệnh nhân:", patient_name)
print("Giới tính    :", gender)
print("Năm sinh     :", patient_date)
print("Số điện thoại:", patient_phone_number)
print("Email        :", patient_email)
print("Triệu chứng  :", patient_symptom)
print("Chi phí khám :", price, "VNĐ")


