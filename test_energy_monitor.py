"""
Module: test_energy_monitor.py
Description: Bộ kiểm thử tự động (Unit Test) cho các hàm xử lý logic và validator.
             Sử dụng framework unittest tiêu chuẩn của Python.
Author: Professional Python Developer
"""

import unittest

from helpers import calculate_consumption, compute_financial_metrics, find_device_by_id
from validators import validate_index_boundary


class TestSmartEnergyMonitor(unittest.TestCase):

    # 1. KIỂM THỬ LOGIC TÍNH ĐIỆN TIÊU THỤ (helpers.py)
    def test_calculate_consumption_normal(self):
        """Ca 1: Tính lượng điện tiêu thụ trong điều kiện vận hành bình thường."""
        # Arrange (Chuẩn bị dữ liệu đầu vào và kết quả kỳ vọng)
        old_idx = 1000.0
        new_idx = 4500.0
        expected_kwh = 3500.0
        
        # Act (Thực thi hàm)
        result = calculate_consumption(old_idx, new_idx)
        
        # Assert (Xác minh kết quả)
        self.assertEqual(result, expected_kwh)

    def test_calculate_consumption_zero(self):
        """Ca 2: Kiểm tra biên khi thiết bị không tiêu thụ điện (chỉ số cũ = chỉ số mới)."""
        result = calculate_consumption(2000.0, 2000.0)
        self.assertEqual(result, 0.0)


    # 2. KIỂM THỬ LOGIC TÀI CHÍNH & CHIẾT KHẤU (helpers.py)
    def test_financial_metrics_under_threshold(self):
        """Ca 3: Tổng sản lượng DƯỚI ngưỡng nhận chiết khấu (< 50,000 kWh -> Chiết khấu 0%)."""
        total_kwh = 10000.0  # Đơn giá 3000 VND/kWh -> Tiền gốc: 30.000.000 VND
        
        discount_pct, final_cost = compute_financial_metrics(total_kwh)
        
        self.assertEqual(discount_pct, 0.0)
        self.assertEqual(final_cost, 30000000.0)

    def test_financial_metrics_at_threshold(self):
        """Ca 4: Tổng sản lượng ĐẠT ĐÚNG ngưỡng chiết khấu (>= 50,000 kWh -> Chiết khấu 3%)."""
        total_kwh = 50000.0  # Tiền gốc: 150.000.000 VND -> Giảm 3% (4.500.000 VND)
        
        discount_pct, final_cost = compute_financial_metrics(total_kwh)
        
        self.assertEqual(discount_pct, 3.0)
        self.assertEqual(final_cost, 145500000.0)

    def test_financial_metrics_above_threshold(self):
        """Ca 5: Tổng sản lượng VƯỢT TRÊN ngưỡng chiết khấu (Ví dụ 60,000 kWh -> Chiết khấu 3%)."""
        total_kwh = 60000.0  # Tiền gốc: 180.000.000 VND -> Giảm 3% (5.400.000 VND)
        
        discount_pct, final_cost = compute_financial_metrics(total_kwh)
        
        self.assertEqual(discount_pct, 3.0)
        self.assertEqual(final_cost, 174600000.0)


    # 3. KIỂM THỬ LOGIC XÁC THỰC BIÊN ĐẦU VÀO (validators.py)
    def test_validate_index_boundary_valid(self):
        """Ca 6: Xác thực thành công khi chỉ số mới lớn hơn hoặc bằng chỉ số cũ."""
        is_valid = validate_index_boundary(old_index=1500.0, new_index=2000.0)
        self.assertTrue(is_valid)

    def test_validate_index_boundary_invalid(self):
        """Ca 7: Xác thực thất bại (Báo lỗi hệ thống) khi chỉ số mới nhỏ hơn chỉ số cũ."""
        is_valid = validate_index_boundary(old_index=2000.0, new_index=1500.0)
        self.assertFalse(is_valid)


    # 4. KIỂM THỬ TIỆN ÍCH TÌM KIẾM THEO ID (helpers.py)
    def test_find_device_by_id_success(self):
        """Ca 8: Tìm thấy chính xác thiết bị khi cung cấp mã ID hợp lệ."""
        mock_db = [
            {"id": "M01", "location": "Shop A"},
            {"id": "M02", "location": "Shop B"}
        ]
        device = find_device_by_id(mock_db, "M02")
        self.assertIsNotNone(device)
        self.assertEqual(device["location"], "Shop B")

    def test_find_device_by_id_fail(self):
        """Ca 9: Hàm phải trả về None khi tìm kiếm mã ID không tồn tại trên hệ thống."""
        mock_db = [{"id": "M01", "location": "Shop A"}]
        device = find_device_by_id(mock_db, "M99")
        self.assertIsNone(device)


if __name__ == '__main__':
    unittest.main()