"""
Задание 3: Разница между датами
"""
from datetime import datetime

dt1 = datetime.strptime("01-12-2025 16:07:5", "%d-%m-%Y %H:%M:%S")
dt2 = datetime.strptime("31-12-2025 10:32:45", "%d-%m-%Y %H:%M:%S")
diff = dt2 - dt1
print(f"dt1: {dt1}")
print(f"dt2: {dt2}")
print(f"Разница: {diff}")
print(f"Дней: {diff.days}")
print(f"Всего секунд: {diff.total_seconds()}")