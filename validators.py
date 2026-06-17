"""
Module: validators.py
Description: Tầng xác thực dữ liệu đầu vào (Validation Layer).
"""
from config import logger

def validate_float_input(prompt_message: str) -> float:
    """Bắt kỹ thuật viên nhập đúng định dạng số thực >= 0 trực tiếp tại console."""
    while True:
        try:
            user_input = input(prompt_message).strip()
            value = float(user_input)
            if value < 0:
                print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            return value
        except ValueError:
            logger.error("Kỹ thuật viên nhập sai định dạng số (ValueError) tại luồng Console.")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Vui lòng nhập một số hợp lệ!")


def validate_menu_choice(choice_str: str, min_val: int, max_val: int) -> int:
    """Xác thực lựa chọn chức năng Menu điều phối."""
    choice = int(choice_str)
    if choice < min_val or choice > max_val:
        raise ValueError("Lựa chọn nằm ngoài phạm vi danh mục hệ thống.")
    return choice


def validate_index_boundary(old_index: float, new_index: float) -> bool:
    """Kiểm tra điều kiện biên logic nghiệp vụ của chỉ số điện năng."""
    if new_index < old_index:
        print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
        return False
    return True