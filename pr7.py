# Задание 1
# a = ("аб.вг.де.е")
# c = "."
# col = a.split(c)
# print(f" a = ", col)
# Задание 2
# s = input("Введите строку: ")
# a = input("Введите символ для поиска: ")
# b = a.lower()
# c = s.lower().count(a)
# d = s.replace(b, b.upper())
# print(f"Количество включений символа '{a}': {c}")
# print(f"Измененная строка: {d}")
# Задание 3
alfavito = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯ"
char_to_num = {}
num_to_char = {}
nomer = 1
for bukva in alfavito:
    char_to_num[bukva] = nomer
    num_to_char[nomer] = bukva
    nomer += 1
clovopacana = input("Введите слово: ")
cdvig = int(input("Введите число (сдвиг): "))
shifr = ""
for bukva in clovopacana:
    bukva1 = bukva.upper()
    if bukva1 in char_to_num:
        текущий_номер = char_to_num[bukva1]
        новый_номер = текущий_номер + cdvig
        while новый_номер > 33:
            новый_номер = новый_номер - 33
        новая_буква = num_to_char[новый_номер]
        if bukva.isupper():
            shifr += новая_буква
        else:
            shifr += новая_буква.lower()
    else:
        shifr += bukva
print("Зашифрованное слово:", shifr)
расшифрованное = ""
for bukva in shifr:
    bukva1 = bukva.upper()
    if bukva1 in char_to_num:
        текущий_номер = char_to_num[bukva1]
        новый_номер = текущий_номер - cdvig
        while новый_номер < 1:
            новый_номер = новый_номер + 33
        новая_буква = num_to_char[новый_номер]
        if bukva.isupper():
            расшифрованное += новая_буква
        else:
            расшифрованное += новая_буква.lower()
    else:
        расшифрованное += bukva
print("Расшифрованное слово:", расшифрованное)
