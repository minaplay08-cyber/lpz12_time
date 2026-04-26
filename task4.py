"""
Задание 4: Текущее время
"""
from datetime import datetime

now = datetime.now()
weekdays = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
print(f"{now.hour:02d}:{now.minute:02d}:{now.second:02d}")
print(f"{now.year}/{now.month:02d}/{now.day:02d}:{weekdays[now.weekday()]}")