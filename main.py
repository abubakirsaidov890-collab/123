
name = input("Введите ваше имя: ")
age = int(input("Введите ваш возраст: "))
subject = input("Введите любимый предмет: ")

if age < 0:
    print("Ошибка: возраст не может быть меньше 0")
else:
    years = 30 - age

    print(f"Привет, {name}! Тебе {age} лет. Твой любимый предмет — {subject}. До 30 лет осталось {years} лет.")

