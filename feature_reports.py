"""
Module: feature_reports.py
Description: Tổng hợp dữ liệu vận hành phân xưởng và kết xuất biểu mẫu tài chính.
"""
from typing import List, Dict
from config import logger
from helpers import calculate_consumption, compute_financial_metrics

def handle_financial_report(devices_list: List[Dict]) -> None:
    logger.debug("Khởi chạy luồng tổng hợp chi phí năng lượng.")
    
    if not devices_list:
        print("Hệ thống chưa ghi nhận dữ liệu phần cứng nào để xuất báo cáo!")
        return

    # Sử dụng List Comprehension và hàm tính toán bổ trợ để tính tổng sản lượng phân xưởng
    total_kwh = sum(calculate_consumption(d['old_index'], d['new_index']) for d in devices_list)
    discount_pct, final_cost = compute_financial_metrics(total_kwh)

    print("\n=============================================")
    print("       BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG TIÊU THỤ   ")
    print("=============================================")
    print(f" Tổng lượng điện tiêu thụ:  {total_kwh:,.1f} kWh")
    print(f" Tỷ lệ chiết khấu áp dụng: {discount_pct}%")
    print(f" Tổng tiền điện thanh toán: {final_cost:,.1f} VND")
    print("=============================================\n")