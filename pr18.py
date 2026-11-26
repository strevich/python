#Задание 1
class LivingBeing:
    pass
class Acellularia(LivingBeing):
    pass
class Virus(Acellularia):
    pass
class Cellularia(LivingBeing):
    pass
class Prokaryota(Cellularia):
    pass
class Bacteria(Prokaryota):
    pass
class Eukaryota(Cellularia):
    pass
class Unicellularia(Eukaryota):
    pass
class Fungi(Eukaryota):
    pass
class Plantae(Eukaryota):
    pass
class Animalia(Eukaryota):
    pass
#Задание 2
class Transport:
    pass
class LandTransport(Transport):
    pass
class RoadTransport(LandTransport):
    pass
class Car(RoadTransport):
    pass
class Sedan(Car):
    pass
class Truck(RoadTransport):
    pass
class Bus(RoadTransport):
    pass
class Motorcycle(RoadTransport):
    pass
class RailTransport(LandTransport):
    pass
class Train(RailTransport):
    pass
class Tram(RailTransport):
    pass
class Metro(RailTransport):
    pass
class WaterTransport(Transport):
    pass
class SurfaceShip(WaterTransport):
    pass
class Boat(SurfaceShip):
    pass
class Yacht(SurfaceShip):
    pass
class Ferry(SurfaceShip):
    pass
class Submarine(WaterTransport):
    pass
class AirTransport(Transport):
    pass
class Airplane(AirTransport):
    pass
class PassengerPlane(Airplane):
    pass
class CargoPlane(Airplane):
    pass
class Helicopter(AirTransport):
    pass
class Airship(AirTransport):
    pass
class SpaceTransport(Transport):
    pass
class Rocket(SpaceTransport):
    pass
class SpaceStation(SpaceTransport):
    pass
#Задание 3
import math
class Shape:
    def perimeter(self):
        return 0
    def area(self):
        return 0
    def description(self):
        return "Геометрическая фигура"
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def perimeter(self):
        return 2 * math.pi * self.radius
    def area(self):
        return math.pi * (self.radius ** 2)
    def description(self):
        return "Круг"
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def area(self):
        return self.width * self.height
    def description(self):
        return "Прямоугольник"
class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
    def description(self):
        return "Квадрат"
class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def perimeter(self):
        return self.a + self.b + self.c
    def area(self):
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
    def description(self):
        return "Треугольник"

shapes = [Circle(5), Rectangle(4, 6), Square(5), Triangle(3, 4, 5)]
for shape in shapes:
    print(f"{shape.description()}: периметр = {shape.perimeter():.2f}, площадь = {shape.area():.2f}")
#Задание 4
class Profile:
    def __init__(self, profession):
        self.profession = profession
    def info(self):
        return ""
    def describe(self):
        print(f"Профессия: {self.profession}. {self.info()}")
class Vacancy(Profile):
    def __init__(self, profession, salary, company="Не указана"):
        super().__init__(profession)
        self.salary = salary
        self.company = company
    def info(self):
        return f"Предлагаемая зарплата: {self.salary} (Компания: {self.company})"
class Resume(Profile):
    def __init__(self, profession, experience):
        super().__init__(profession)
        self.experience = experience
    def info(self):
        return f"Стаж работы: {self.experience}"
vacancy = Vacancy("Python-разработчик", "150 000 руб.", "ТехноСофт")
resume = Resume("Python-разработчик", "3 года")
vacancy.describe()
resume.describe()

