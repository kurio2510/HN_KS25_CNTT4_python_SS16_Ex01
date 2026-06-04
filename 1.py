# (1) Phân tích lỗi

# 1. Vì sao strip() và title() không có tác dụng?
# Vì String trong Python là immutable (bất biến) Các hàm này trả về chuỗi mới chứ không sửa chuỗi gốc
# raw_diagnosis = raw_diagnosis.strip().title()

# 2. Vì sao extend() làm chuỗi bị tách thành từng ký tự?
# extend() thêm từng phần tử của đối tượng iterable vào list Với String, mỗi ký tự là một phần tử
# lst.extend("ABC")
# # ['A', 'B', 'C']

# 3. Thay extend() bằng gì?
# Dùng:
# append()
# để thêm cả chuỗi vào list như một phần tử duy nhất

# (2) Code đã sửa
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)