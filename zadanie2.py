print("="*50)
print("ЗАДАЧА 2")
print("="*50)
total_seconds = 3665
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60
print(f"Всего секунд: {total_seconds}")
print(f"Время: {hours}:{minutes}:{seconds}")