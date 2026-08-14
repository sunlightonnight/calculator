# Калькулятор

Простой калькулятор в консоли на Python. Поддерживает сложение, вычитание, умножение, деление и выход.

A simple command-line calculator in Python. Supports addition, subtraction, multiplication, division, and exit.

---

## Как запустить / How to run

1. Установи Python 3.x / Install Python 3.x
2. Скачай файл `calculator.py` / Download `calculator.py`
3. Запусти в терминале: `python calculator.py` / Run in terminal: `python calculator.py`

---

## Команды / Commands

1. Сложение (+) / Addition (+)
2. Вычитание (-) / Subtraction (-)
3. Умножение (*) / Multiplication (*)
4. Деление (/) / Division (/)
5. Выход / Exit

---

## Пример / Example

--- КАЛЬКУЛЯТОР ---

1. Сложение (+)
2. Вычитание (-)
3. Умножение (*)
4. Деление (/)
5. Выход

Введите первое число: 10
Введите второе число: 5
Введите номер операции: 1
Результат: 15

---

## Код / Code

```python
def calculator():
    print("--- КАЛЬКУЛЯТОР ---\n")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Выход\n")

    while True:
        try:
            choice = int(input("Введите номер операции: "))
            if choice == 5:
                print("Выход из калькулятора.")
                break
            if choice < 1 or choice > 5:
                print("Ошибка! Выберите номер от 1 до 5.")
                continue

            num1 = float(input("Введите первое число: "))
            num2 = float(input("Введите второе число: "))

            if choice == 1:
                result = num1 + num2
                print(f"Результат: {result}")
            elif choice == 2:
                result = num1 - num2
                print(f"Результат: {result}")
            elif choice == 3:
                result = num1 * num2
                print(f"Результат: {result}")
            elif choice == 4:
                if num2 == 0:
                    print("Ошибка! Деление на ноль невозможно.")
                else:
                    result = num1 / num2
                    print(f"Результат: {result}")
        except ValueError:
            print("Ошибка! Нужно ввести число, а не буквы.")

if __name__ == "__main__":
    calculator()
```

---

## Автор / Author

**sunlightonnight**

---

## Лицензия / License

MIT
