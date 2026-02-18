print("Мини-калькулятор")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

operation = input("Выберите операцию (+, -, *, /): ")

if operation == "+":
    print("Результат:", a + b)
elif operation == "-":
    print("Результат:", a - b)
elif operation == "*":
    print("Результат:", a * b)
elif operation == "/":
    if b != 0:
        print("Результат:", a / b)
    else:
        print("Ошибка: деление на ноль!")
else:
    print("Неизвестная операция")
