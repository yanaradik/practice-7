days = ("Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье")

count = int(input("Сколько выходных на неделе вы хотите? "))
weekends = list(days[-count:])
workdays = list(days[:-count])

print(f"Ваши выходные дни:", weekends)
print(f"Ваши рабочие дни:", workdays)