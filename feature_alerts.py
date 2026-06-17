"""
Module: feature_alerts.py
Description: Phân tích điện năng tiêu thụ đột biến và kiểm soát trạng thái cảnh báo nguy hiểm.
"""
from typing import List, Dict
from config import logger, OVERLOAD_THRESHOLD
from helpers import find_device_by_id, calculate_consumption

def handle_overload_alert(devices_list: List[Dict]) -> None:
    logger.debug("Bắt đầu thực thi logic phân tích trạng thái an toàn tải.")
    
    device_id = input("Nhập mã thiết bị cần cập nhật trạng thái: ").strip()
    device = find_device_by_id(devices_list, device_id)

    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    consumption = calculate_consumption(device['old_index'], device['new_index'])
    
    if consumption > OVERLOAD_THRESHOLD:
        if device['status'] == "Normal":
            device['status'] = "Overload"
            logger.warning(f"[Cảnh báo]: Thiết bị {device_id} có lượng tiêu thụ đạt {consumption:.1f} kWh, kích hoạt OVERLOAD!")
            print(f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD")
        elif device['status'] == "Overload":
            print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
    else:
        print(f"Lượng điện tiêu thụ của thiết bị {device_id} là {consumption:.1f} kWh (Dưới ngưỡng nguy hiểm {OVERLOAD_THRESHOLD} kWh). Không cần chuyển trạng thái.")