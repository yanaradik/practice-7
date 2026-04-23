mylist = [42, 7, 89, 13, 65, 28, 91, 54, 3, 76,
 18, 99, 34, 61, 72, 5, 87, 23, 46, 10,
 58, 94, 31, 67, 82, 15, 39, 70, 2, 53,
 88, 21, 60, 97, 36, 74, 11, 49, 66, 27,
 84, 6, 92, 40, 73, 19, 55, 100, 33, 68,
 42, 7, 89, 23, 55]

seen = set()
duplicates = set()
for i in mylist:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
if duplicates:
    print("Повторяющиеся элементы:", duplicates)
else:
    print("Повторяющихся элементов нет")