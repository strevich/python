print("Задание 1 ")
i = int(input("Введите число: "))
a = 0
b = 1
n = 1
print("Квадраты чисел до введенного числа:")
while n <= i:
    print(n**2)
    n += 1
print()
print("Задание 2")
print("Последовательность чисел до введенного числа:")
n =1
while n <= i:
    print(n)
    n*=2
print()
print("Ряд Фибоначчи:")
while a <= i:
    print(a)
    a, b = b, a+b
print("Готово! \U0001F600 \U0001F600 \U0001F600 \U0001F600 \U0001F600 \U0001F600 \U0001F600 \U0001F600")

