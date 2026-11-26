text = ""
while True:
    line = input("Введите цифры: ")
    if line == "Конец":
        break
    text += line.lower()

if text:
    print(max(text, key=text.count))

digits = input("Введите цифры: ")
if digits:
    current = digits[0]
    count = 0
    for char in digits:
        if char == current:
            count += 1
        else:
            print(f"{current} {count}")
            current = char
            count = 1
    print(f"{current} {count}")

# Возведение в степень
n = int(input("Введите количество цифр для возведения в степень: "))
numbers = [int(input("Введите цифру: ")) for _ in range(n)]
p = int(input("Введите степень: "))

for num in numbers:
    print(num**p)