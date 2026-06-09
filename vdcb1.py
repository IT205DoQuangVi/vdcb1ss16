# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]


# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Lỗi 1:
    # String là immutable nên strip() và title()
    # không làm thay đổi chuỗi gốc.
    # Phải gán lại kết quả cho biến.
    raw_diagnosis = raw_diagnosis.strip().title()

    # Lỗi 2:
    # extend() với String sẽ tách chuỗi thành từng ký tự
    # rồi thêm vào list.
    # Cần dùng append() để thêm nguyên chuỗi.
    current_list.append(raw_diagnosis)

    return current_list


# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)