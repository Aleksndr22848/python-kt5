print("="*50)
print("ЗАДАЧА 4")
print("="*50)
try:
    number = int(input("Введите трёхзначное число: "))
    if 100 <= number <= 999:
        digit1 = number // 100
        digit2 = (number // 10) % 10
        digit3 = number % 10
        sum_digits = digit1 + digit2 + digit3
        product_digits = digit1 * digit2 * digit3
        result = product_digits - sum_digits
        print(f"Число: {number}")
        print(f"Цифры: {digit1}, {digit2}, {digit3}")
        print(f"Сумма цифр: {sum_digits}")
        print(f"Произведение цифр: {product_digits}")
        print(f"Результат (произведение - сумма): {result}")
    else:
        print("Ошибка: Введите ТРЁХЗНАЧНОЕ число (от 100 до 999)!")
except ValueError:
    print("Ошибка: Введите целое число!")