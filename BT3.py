patient_name = str(input("Họ và tên bệnh nhân: "))

patient_id = int(input("Mã bệnh nhân: "))

department = str(input("Khoa/Phòng khám chỉ định: "))

treatment_id = "BN" + str(patient_id)

print(f"Bệnh nhân: {patient_name} - Mã BA: {treatment_id} - Chuyển tới: {department}")

# input: mã bệnh nhân,tên bệnh nhân,khoa chỉ định
# trong đó có mã bệnh nhân là kiểu int, còn lại là str
# Để tạo mã bệnh án, sử dụng nỗi chuỗi cho chuỗi BN và ép kiểu str cho mã bệnh nhân để tạo mã bệnh án