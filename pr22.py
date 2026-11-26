import csv
n = int(input("Введите количество контактов: "))
with open("contacts.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["name", "contact"])
    for i in range(n):
        name = input(f"Введите имя контакта {i + 1}: ")
        contact = input(f"Введите телефон или email {i + 1}: ")
        writer.writerow([name, contact])

#Задание 2
import csv
with open("table.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")
    for row in reader:
        print(" | ".join(row))
#Задание 3
import csv
old_file = input("Введите имя исходного csv-файла: ")
new_codirovka = input("Введите новую кодировку: ")
new_raxdelitel = input("Введите новый разделитель: ")
new_file = input("Введите имя нового файла: ")
with open(old_file, "r", encoding="utf-8") as f_in:
    reader = csv.reader(f_in, delimiter=",")
    data = list(reader)
with open(new_file, "w", encoding=new_codirovka, newline="") as f_out:
    writer = csv.writer(f_out, delimiter=new_raxdelitel)
    writer.writerows(data)

