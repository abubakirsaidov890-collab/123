
number = int(input("Введите число: "))

is_even = number % 2 == 0
is_positive = number > 0

if number == 0:
    print("Число равно нулю")
elif is_even and is_positive:
    print("Чётное и положительное")
elif is_even and number < 0:
    print("Чётное и отрицательное")
elif not is_even and is_positive:
    print("Нечётное и положительное")
elif not is_even and number < 0:
    print("Нечётное и отрицательное")
