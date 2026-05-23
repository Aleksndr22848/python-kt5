print("="*50)
print("ЗАДАЧА 5")
print("="*50)
exchange_rate = 90.5
dollars = 50
commission_percent = 2.5
commission_rate = commission_percent / 100
rubles = dollars * exchange_rate
rubles_with_commission = rubles * (1 + commission_rate)
print(f"Курс доллара: {exchange_rate} руб.")
print(f"Хотите купить: {dollars}$")
print(f"Сумма без комиссии: {rubles} руб.")
print(f"Комиссия {commission_percent}%: {rubles * commission_rate} руб.")
print(f"Итоговая сумма списания: {rubles_with_commission} руб.")