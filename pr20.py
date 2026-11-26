import math
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def move(self, dx, dy):
        self.x = self.x + dx
        self.y = self.y + dy
    def distance(self, other=None):
        if other == None:
            return math.sqrt(self.x**2 + self.y**2)
        else:
            return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

p = Point(4, 5)
print("До:", p.x, p.y)
p.move(5, -1)
print("После:", p.x, p.y)
#Задание 2
import math
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def move(self, dx, dy):
        self.x = self.x + dx
        self.y = self.y + dy
    def distance(self, other=None):
        if other == None:
            d = math.sqrt(self.x**2 + self.y**2)
            return d
        else:
            d = math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)
            return d

p1 = Point(7, 8)
p2 = Point(6, 7)
print("От p1 до начала координат:", p1.distance())
print("От p1 до p2:", p1.distance(p2))
#Задание 3
print("Я не знаю 67")
