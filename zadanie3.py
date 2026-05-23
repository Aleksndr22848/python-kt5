print("="*50)
print("ЗАДАЧА 3")
print("="*50)
try:
    weight = float(input("Введите ваш вес (в кг): "))
    height_cm = float(input("Введите ваш рост (в см): "))
    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)
    bmi_rounded = round(bmi, 1)
    print(f"Вес: {weight} кг")
    print(f"Рост: {height_cm} см ({height_m} м)")
    print(f"Индекс массы тела (ИМТ): {bmi_rounded}")
except ValueError:
    print("Ошибка: Введите числа!")