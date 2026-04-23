import random

our_group = ("Гунько", "Метель", "Иванов", "Степанова", "Роева", "Утгоф", "Маркеви", "Машнина", "Фомина", "Подвицкий")
over_group = ("Новикова", "Лукьянченко", "Серова", "Ушмаева", "Иванов", "Хрящева", "Сельницева", "Куматренко", "Якупова", "Чалкина")
new_group = tuple(
    random.choice((random.choice(our_group), random.choice(over_group)))
    for _ in range(5))
print("Первая группа:", our_group)
print("Вторая группа:", over_group)
print("Спортивная команда:", new_group)
print("Длина:", len(new_group))

a_team = tuple(sorted(new_group))
print("Команда по алфавиту:", a_team)

count = new_group.count("Иванов")
if count > 0:
    print(f'Студент "Иванов" входит в команду. Встречается {count} раз(а).')
else:
    print('Студент "Иванов" НЕ входит в команду. Встречается 0 раз.')