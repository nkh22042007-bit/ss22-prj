"""
Module: feature_indices.py
Description: Tiếp nhận dữ liệu kiểm tra từ kỹ thuật viên và ghi nhận vào mô hình dữ liệu.
"""
import logging 
from typing import List, Dict
from config import logger
from helpers import find_device_by_id
from validators import validate_float_input, validate_index_boundary

def handle_update_indices(devices_list: List[Dict]) -> None:
    logger.debug("Khởi chạy tiến trình cập nhật số liệu tiêu thụ.")
    
    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip()
    device = find_device_by_id(devices_list, device_id)

    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        logging.error("Lỗi: Mã thiết bị không tồn tại!")
        return

    # Thu thập chỉ số cũ và chỉ số mới có bẫy lỗi bọc ngoài
    old_index = validate_float_input(f"Nhập chỉ số cũ (Hiện tại: {device['old_index']}): ")
    
    while True:
        new_index = validate_float_input(f"Nhập chỉ số mới (Hiện tại: {device['new_index']}): ")
        if not validate_index_boundary(old_index, new_index):
            continue
        break

    device['old_index'] = old_index
    device['new_index'] = new_index
    
    logger.info(f"[Thành công]: Thiết bị {device_id} đã check-in số liệu mới.")
    print(f"[Thành công]: Cập nhật thành công số liệu cho thiết bị {device_id}!")