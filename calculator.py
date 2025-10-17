
print("=== КАЛЬКУЛЯТОР ===")

num1 = float(input("Введите первое число: "))

num2 = float(input("Введите второе число: "))

print(f"\nРезультаты:")

print(f"Сумма: {num1 + num2}")

print(f"Разность: {num1 - num2}")

print(f"Умножение: {num1 * num2}")

if num2 != 0:

    print(f"Деление: {num1 / num2}")

else:

    print("Деление: на ноль делить нельзя!")

