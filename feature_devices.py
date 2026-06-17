"""
Module: feature_devices.py
Description: Thực thi việc kết xuất giao diện hiển thị danh sách thiết bị giám sát.
"""
from typing import List, Dict
from config import logger

def handle_view_devices(devices_list: List[Dict]) -> None:
    logger.debug(f"Yêu cầu hiển thị bảng danh sách thiết bị. Quy mô hiện tại: {len(devices_list)}")
    
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    header = f"{'MÃ THIẾT BỊ':<15} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':>12} | {'CHỈ SỐ MỚI':>12} | {'TRẠNG THÁI':<12}"
    print("\n" + "=" * len(header))
    print(header)
    print("-" * len(header))
    for d in devices_list:
        print(f"{d['id']:<15} | {d['location']:<25} | {d['old_index']:>12.1f} | {d['new_index']:>12.1f} | {d['status']:<12}")
    print("=" * len(header) + "\n")