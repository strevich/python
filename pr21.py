#Задание 1
import random
spisok = []
for i in range(50):
    chislo = random.randint(-49, 49)
    spisok.append(chislo)
print("Исходный список:", spisok)
res = list(filter(lambda x: x > 0 and x % 2 != 0, spisok))
print("Результат:", res)
#Задание 2
n = int(input("Введите количество людей: "))
spisok = []
for i in range(n):
    dannie = input("Введите Фамилию Имя Отчество Возраст Пол через пробел: ").split()
    fam = dannie[0]
    imya = dannie[1]
    otch = dannie[2]
    vozrast = int(dannie[3])
    pol = dannie[4]
    chelovek = (fam, imya, otch, vozrast, pol)
    spisok.append(chelovek)
spisok.sort(key=lambda x: (x[4], x[1]))
print("\nОтсортированный список:")
for p in spisok:
    inicialy = p[1][0] + "." + p[2][0] + "."
    print(f"{p[0]} {inicialy}, {p[4]}, {p[3]}")
#Задание 3
vvod = input("Введите числа через пробел: ").split()
chisla = []
for x in vvod:
    chisla.append(int(x))
srednee = sum(chisla) / len(chisla)
res = list(map(lambda x: (x - srednee) ** 2, chisla))
print("Среднее значение:", srednee)
print("Квадраты разностей:", res)
