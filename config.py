"""
Module: config.py
Description: Quản lý hằng số nghiệp vụ và cấu hình hệ thống ghi log (Logging).
"""
import logging

# Thiết lập hệ thống Logger phục vụ điều tra lỗi (Debugging) chuẩn Dev Python
logging.basicConfig(
    filename = 'SmartEnergyMonitor.log',
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
    datefmt="%d-%m-%Y %H:%M:%S",
    encoding ='UTF-8'
)
logger = logging.getLogger("SmartEnergyMonitor")

# Hằng số nghiệp vụ (Business Rules Constants)
ELECTRICITY_RATE = 3000      
OVERLOAD_THRESHOLD = 5000     
DISCOUNT_THRESHOLD = 50000    
DISCOUNT_PERCENT = 3.0        