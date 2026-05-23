print("="*50)
print("ЗАДАЧА 1")
print("="*50)
price = 1200
discount = 0.15
tax = 0.20
after_discount = price - (price * discount)
final_price = after_discount + (after_discount * tax)
print(f"Исходная цена: {price} руб.")
print(f"Скидка 15%: {price * discount} руб.")
print(f"Цена после скидки: {after_discount} руб.")
print(f"Налог 20%: {after_discount * tax} руб.")
print(f"Итоговая цена: {final_price} руб.")