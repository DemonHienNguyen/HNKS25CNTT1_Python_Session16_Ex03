""" 
    HÀM find_patient_id_patient_list()
    INPUT: DANH SÁCH, ID MUỐN TÌM
    OUTPUT: GIÁ TRỊ CHỈ SỐ TRONG MẢNG HOẶC -1
    HÀM check_is_empty()
    INPUT:DANH SÁCH BỆNH NHÂN
    OUTPUT: TRUE OR FALSE 

    VIỆC TRUYEFN PATIENT_LIST VÀO HÀM THỰC CHẤT TA ĐANG CHIA VÙNG BỘ NHỚ 
    CHO HÀM THÌ ĐÓ THỨC LÀ NÓ SẼ TRỎ ĐẾN BỘ NHỚ CỦA LIST ĐÓ
    TỪ ĐÓ NẾU TA CẬP NHẬT THÌ LIST CŨNG SẼ CẬP NHẬT THEO
"""
LINE = "-"*83
patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def find_patient_id_patient_list(patients_list, id_wanna_find):
    return next((i for i, value in enumerate(patients_list) if value[0] == id_wanna_find), -1)
def check_is_empty(patients_list):
    if not patients_list:
        return True
    return False
def check_is_a_number(numer):
    """
    HÀM ĐỂ CHECK NHẬN CÓ THỂ LÀ SOOS HAY KHÔNG !
    INPUT: BIẾN CẦN CHECK 
    OUTPUT: TRẢ VỀ BIẾN ĐÓ ĐƯỢC ÉP THÀNH INT HOẶC CÓ THỂ LÀ FALSE
    """
    try:
        if(check_is_empty_word(numer)):
            return False
        numer = int(numer)
        return numer
    except:
        return False
def check_is_empty_word(words):
    """ 
    HÀM ĐỂ CHECK XEM CÓ THẺ CHỮ CÓ ĐỂ TRỐNG KHÔNG !
    INPUT: CHỮ CẦN MUỐN CHECK
    OUTPUT: TRUE HOẶC LÀ FALSE NẾU SAI
    """
    if(words.isspace() or not words):
        return True
    return False 

def check_male_or_female(gender_input):
    """ 
    HÀM CHECK NGƯỜI DÙNG CÓ PHẢI NHẬP LÀ NAM HAY NỮ
    INPUT: BIẾN KHI NHẬP GIỚI TÍNH
    OUTPUT: TRUE HOẶC FALSE
    """
    if(check_is_empty_word(gender_input)):
        return False
    if(gender_input.lower() not in ["nam", "nu"]):
        return False
    return True 

def display_patient(patient_list):
    """ 
        HÀM ĐỂ HIỆN DANH SÁCH BỆNH NHÂN ĐIỀU TRỊ
        INPUT: DANH SÁCH BỆNH NHÂN
        OUTPUT: CÓ THỂ IN RA THEO BẢNG HOẶC IN LÀ KHOOGN CÓ BỆNH NHÂN NÀO
    """
    if(check_is_empty(patient_list)):
        print("Hiện không có bệnh nào đang điều trị !")
    else:
        print(" DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ ".center(83, "-"))
        print(f"{"MÃ":<10} | {"TÊN":30} | {"GIỚI TÍNH":<20} | {"BỆNH":<20}")
        print(LINE)
        for i, value in enumerate(patient_list):
            print(f"{value[0]:<10} | {value[1]:<30} | {value[2]:<20} | {value[3]:<20} ")
        print(LINE)
def insert_patient(patient_list):
    """ 
        HÀM THÊM BỆNH NHÂN MỚI VÀO DANH SÁCH
        INPUT: NHẬP DANH SÁCH VÀO BỆNH NHÂN
        OUTPUT: THÔNG BÁO THÊM THÀNH CÔNG
    """
    print(" TIẾP NHẬN BỆNH NHÂN MỚI ".center(83, "-"))
    while True: 
        patient_code = input("Vui lòng nhập mã bệnh nhân: ").upper()
        if(check_is_empty_word(patient_code)):
            print("Mã bệnh nhân không được trống !")
            continue
        if(find_patient_id_patient_list(patient_list, patient_code) != -1):
            print("Mã bệnh nhân đã tồn tại tỏng hệ thống ! vui lòng kiểm tra lại !")
            continue 
        break 
    while True:
        patient_name = input("Vui lòng nhập tên bệnh nhân: ")
        if(check_is_empty_word(patient_name)):
            print("Tên bệnh nhân không được để trống !")
            continue 
        break 
    while True:
        patient_gender = input("Vui lòng nhập giới tính của bệnh nhân: ").title()
        if(not check_male_or_female(patient_gender)):
            print("Giới tính không được để trống hoặc không được nhập ngoài [Nam hoặc Nu] !")
            continue 
        break 
    while True:
        phobia = input("Nhập chuẩn đoán bệnh: ")
        if(check_is_empty_word(phobia)):
            print("Bệnh không thể nhập trống !")
            continue 
        break 
    patient_list.append(
        [patient_code.strip(), patient_name.strip(), patient_gender.strip(), phobia.strip()]
    )
    print("Tiếp nhận bệnh nhân thành công !")

def update_patient(patients_list):
    """ 
    HÀM ĐỂ CẬP NHẬT LẠI BỆNH CỦA BỆNH NHÂN VÀ CÓ FORMAT LẠI 
    INPUT: DANH SÁCH BỆNH NHÂN
    OUTPUT: THAY ĐỔI ĐƯỢC TÊN BỆNH MỚI
    """
    print(" TIẾP NHẬN BỆNH NHÂN MỚI ".center(83, "-"))
    while True: 
        patient_code = input("Vui lòng nhập mã bệnh nhân: ").upper()
        if(check_is_empty_word(patient_code)):
            print("Mã bệnh nhân không được trống !")
            continue
        if(find_patient_id_patient_list(patients_list, patient_code) == -1):
            print("Mã bệnh nhân không tồn tại !")
            continue 
        break
    find_index = find_patient_id_patient_list(patients_list, patient_code)
    print(
        f"Tìm thấy bệnh nhân: {patients_list[find_index][1]} \n"
        f"Chuẩn đoán bệnh hiện tại: {patients_list[find_index][3]} \n"
    )
    while True:
        new_phobia = input("Nhập chuẩn đoán bệnh MỚI: ")
        if(check_is_empty_word(new_phobia)):
            print("Bệnh không thể nhập trống !")
            continue 
        break 
    patients_list[find_index][3] = new_phobia.title()
    print("Đã cập nhật bệnh thành công !")

def find_patient_by_phobia(patients_list):
    """ 
        HÀM TÌM THEO TÊN BỆNH CỦA DANH SÁCH BỆNH NHÂN
        INPUT: TÊN DANH SÁCH CỦA BỆNH NHÂN
        OUTPUT: HIỆN RA DANH SÁCH CỦA BỆNH NHÂN SAU KHI TÌM
    """
    count = 0
    print(" TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH ".center(83, "-"))
    while True:
        key_phobia = input("Vui lòng nhập từ khóa tên bệnh: ")
        if(check_is_empty_word(key_phobia)):
            print("Trên bệnh không được để trống !")
            continue 
        break
    print(" KẾT QUẢ TÌM KIẾM ".center(83, "-"))
    print(f"{"MÃ":<10} | {"TÊN":30} | {"GIỚI TÍNH":<20} | {"BỆNH":<20}")
    print(LINE)
    for i, value in enumerate(patients_list):
        if(key_phobia.lower() in value[3].lower()):
            count += 1
            print(f"{value[0]:<10} | {value[1]:<30} | {value[2]:<20} | {value[3]:<20} ")
    print(LINE)
    if(count == 0):
        print("Không tìm thấy bệnh nhân nào phù hợp")
    print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến {f"{key_phobia}"}")
        
def show_menu():
    """ 
    HÀM HIỆN MENU CHO NGƯỜI DÙNG
    INPUT: KHÔNG CÓ
    OUTPUT: HIỆN MENU CHO NGƯỜI DÙNG ĐỂ NHẬP
    """
    return (input(
        f"==== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI ====\n"
        f"[1]. Hiển thị danh sách bệnh nhân \n"
        f"[2]. Tiếp nhận bệnh nhân mới \n"
        f"[3]. Cập nhật chuẩn đoán bệnh tao mã BN \n"
        f"[4]. Tìm kiếm và thống kê theo tên bệnh \n"
        f"[5]. Thoát chương trình \n"
        f"===========================================\n"
        f">>> Nhập lựa chọn của bạn: "
        ))
def main():
    """ 
    HÀM THỰC HIỆN CHÍNH THỨC
    INPUT: KHÔNG
    OUTPUT: KHÔNG 
    """
    while True:
        choose = check_is_a_number(show_menu())
        if(not choose):
            print()
            print("Lựa chọn không phù hợp")
            print()
            continue 
        match choose:
            case 1:
                print()
                display_patient(patient_list=patients)
                print()
            case 2:
                print()
                insert_patient(patient_list=patients)
                print()
            case 3:
                print()
                update_patient(patients_list=patients)
                print()
            case 4:
                print()
                find_patient_by_phobia(patients_list=patients)
                print()
            case 5:
                print()
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                print()
                break 
            case _:
                print("Lựa chọn không phù hợp !")    
            
if __name__ == "__main__":
    main()