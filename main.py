"""
Module: main.py
Description: Điều phối ứng dụng Hệ thống giám sát năng lượng (Smart Energy Monitor).
"""
from config import logger
from validators import validate_menu_choice

# Nạp trực tiếp các tính năng đã được chia nhỏ từ các Module vệ tinh
from feature_devices import handle_view_devices
from feature_indices import handle_update_indices
from feature_alerts import handle_overload_alert
from feature_reports import handle_financial_report

def main():
    devices_list = [
        {"id": "M01", "location": "Mechanical Shop A", "old_index": 1000.0, "new_index": 4500.0, "status": "Normal"},
        {"id": "M02", "location": "Assembly Line B", "old_index": 2000.0, "new_index": 8500.0, "status": "Normal"},
        {"id": "M03", "location": "Packaging Room C", "old_index": 500.0, "new_index": 1200.0, "status": "Overload"}
    ]

    while True:
        print("\n--- SMART ENERGY MONITOR SYSTEM ---")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in số liệu)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        
        choice_input = input("Vui lòng chọn chức năng (1-5): ").strip()
        
        try:
            choice = validate_menu_choice(choice_input, 1, 5)
        except ValueError:
            logger.error("Người dùng chọn phím chức năng không hợp lệ trên Menu.")
            print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
            continue

        
        if choice == 1:
            handle_view_devices(devices_list)
        elif choice == 2:
            handle_update_indices(devices_list)
        elif choice == 3:
            handle_overload_alert(devices_list)
        elif choice == 4:
            handle_financial_report(devices_list)
        elif choice == 5:
            print("Đang đóng luồng kết nối hệ thống. Tạm biệt!")
            break

if __name__ == '__main__':
    main()