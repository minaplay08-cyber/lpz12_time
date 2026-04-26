"""
Задание 2: День недели
"""
from datetime import datetime

dt = datetime(2026, 11, 2)
print(f"Дата: {dt}")
print(f"День недели (понедельник=0): {dt.weekday()}")
print(f"День недели (понедельник=1): {dt.isoweekday()}")