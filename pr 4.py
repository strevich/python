t = input("Введите строку: ")
n = int(input("Введите число до 1000: "))
res = ""
print("Задание 1:")
for i in range(len(t)):
    if i % 2 == 0:
        res += t[i].upper()
    else:
        res += t[i].lower()
print("Результат:", res)
print()
print("Задание 2:")
if n <= 1000:
    for i in range(n + 1):
        print(i)
    print()
else:
    print("Число должно быть не больше 1000!")
print()
print("Задание 3:")
a = []
for i in range(5):
    b = input(i + 1)
    a.append(b)
for i in range(len(a) -1, -1, -1):
    print(a[i])
