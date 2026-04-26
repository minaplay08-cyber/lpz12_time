"""
Задание 5: Epoch дата
"""
from datetime import datetime
import time

epoch_time = int(time.time())
dt = datetime.fromtimestamp(epoch_time)
print(f"Epoch время: {epoch_time}")
print(f"Дата: {dt}")