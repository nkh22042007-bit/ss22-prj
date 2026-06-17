"""
Module: helpers.py
Description: Lớp hàm bổ trợ, xử lý tìm kiếm cấu trúc dữ liệu và thuật toán tài chính lõi.
"""
from typing import List, Dict, Optional
from config import ELECTRICITY_RATE, DISCOUNT_THRESHOLD, DISCOUNT_PERCENT

def find_device_by_id(devices_list: List[Dict], device_id: str) -> Optional[Dict]:
    """Tìm kiếm một thiết bị cụ thể trong bộ nhớ dữ liệu dựa vào mã định danh ID."""
    for device in devices_list:
        if device['id'] == device_id.upper():
            return device
    return None


def calculate_consumption(old_index: float, new_index: float) -> float:
    """Tính toán lượng điện năng tiêu hao thực tế (kWh)."""
    return new_index - old_index


def compute_financial_metrics(total_kwh: float) -> tuple:
    """
    Tính toán chiết khấu hóa đơn dựa trên sản lượng tích lũy của toàn phân xưởng.
    Trả về: (Phần trăm chiết khấu, Tổng chi phí sau chiết khấu)
    """
    discount_pct = DISCOUNT_PERCENT if total_kwh >= DISCOUNT_THRESHOLD else 0.0
    total_cost_before = total_kwh * ELECTRICITY_RATE
    discount_amount = total_cost_before * (discount_pct / 100.0)
    final_cost = total_cost_before - discount_amount
    return discount_pct, final_cost