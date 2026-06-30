while True:
    print("\n--- КАЛЬКУЛЯТОР ---")
    print("\n1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Выход")

    while True:
        try:
            first_numb = int(input("Введите первое число:"))
            break
        except ValueError:
            print("Ошибка! Нужно ввести число. Попробуйте снова.")
    while True:
        try:
            second_numb = int(input("Введите второе число:"))
            break
        except ValueError:
            print("Ошибка! Нужно ввести число. Попробуйте снова.")
    while True:
        try:
            operation = int(input("Введите номер операции:"))
            break
        except ValueError:
            print("Ошибка! Нужно ввести число. Попробуйте снова.")

    if operation == 1:
        print(first_numb + second_numb)
    elif operation == 2:
        print(first_numb - second_numb)
    elif operation == 3:
        print(first_numb * second_numb)
    elif operation == 4:
        print(first_numb / second_numb)
    elif operation == 5:
        print("Выход из калькулятора")
        break
    else:
        print("Неверный ввод. Попробуйте снова.")