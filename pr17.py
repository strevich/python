# Задание 1
class Student:
    def __init__(self, last_name, first_name, middle_name, group):
        self.last_name = last_name
        self.first_name = first_name
        self.middle_name = middle_name
        self.group = group
    def get_short_name(self):
        return f"{self.last_name} {self.first_name}. {self.middle_name}."
    def change_group(self, group):
        self.group = group
    def get_info(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}, {self.group}"

#Задание 2
n = int(input("Введите количество студентов: "))
students = []
for i in range(n):
    print(f"\nСтудент №{i + 1}:")
    last_name = input("Фамилия: ")
    first_name = input("Имя: ")
    middle_name = input("Отчество: ")
    group = input("Группа: ")
    student = Student(last_name, first_name, middle_name, group)
    students.append(student)
print("\nСписок студентов:")
for student in students:
    print(student.get_info())
with open("students.txt", "w", encoding="utf-8") as file:
    for student in students:
        file.write(student.get_info() + "\n")
#Задание 3
class PositiveNegativeNumbers:
    def __init__(self):
        self.numbers = []
    def add_number(self, number):
        self.numbers.append(number)
    def get_positive_numbers(self):
        return [num for num in self.numbers if num > 0]
    def get_negative_numbers(self):
        return [num for num in self.numbers if num < 0]
classifier = PositiveNegativeNumbers()
test_data = [15, -4, 8, 0, -23, 42, -1]
for item in test_data:
    classifier.add_number(item)
print("Положительные числа:", classifier.get_positive_numbers())
print("Отрицательные числа:", classifier.get_negative_numbers())



