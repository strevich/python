    #Задание 1
class Box:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height
    def volume(self):
        return self.length * self.width * self.height
    def __add__(self, other):
        return Box(
            self.length + other.length,
            self.width + other.width,
            self.height + other.height
        )
    def __str__(self):
        return f"Box(Длина={self.length}, Ширина={self.width}, Высота={self.height}, Объём={self.volume()})"
    #Сравнение коробок
    def __eq__(self, other):
        return self.volume() == other.volume()
    def __ne__(self, other):
        return self.volume() != other.volume()
    def __lt__(self, other):
        return self.volume() < other.volume()
    def __gt__(self, other):
        return self.volume() > other.volume()
    def __le__(self, other):
        return self.volume() <= other.volume()
    def __ge__(self, other):
        return self.volume() >= other.volume()
    #Коробки
box1 = Box(12, 15, 26)
box2 = Box(14, 15, 16)
box3 = Box(12, 15, 36)
print("Коробка 1: ", box1)
print("Коробка 2: ", box2)
print("Коробка 3: ", box3)
    #Сложение коробок
box4 = box1 + box2
print("Сумма коробки 1 и 2: ", box4)
    #Сравнение коробок
print("Равенство 1 и 3 коробки: ", box1 == box3)
print("Неравенство 1 и 2 коробки: ", box1 != box2)
print("2 коробка меньше чем 1?: ", box2 < box1)
print("4 коробка больше чем 1?: ", box4 > box1)
print("1 коробка меньше или равна 3 коробке?: ", box1 <= box3)
print("1 коробка больше или равна 2 коробке?: ", box1 >= box2)
#Задание 2
class Color:
    def __init__(self, red, green, blue):
        if not (0 <= red <= 255 and 0 <= green <= 255 and 0 <= blue <= 255):
            print("Значения цветов должны быть от 0 до 255.")
        self.red = red
        self.green = green
        self.blue = blue
    def __add__(self, other):
        return Color(
            (self.red + other.red) % 256,
            (self.green + other.green) % 256,
            (self.blue + other.blue) % 256
        )
    def __sub__(self, other):
        return Color(
            (self.red - other.red) % 256,
            (self.green - other.green) % 256,
            (self.blue - other.blue) % 256
        )
    def __str__(self):
        return f"color({self.red}, {self.green}, {self.blue})"
    def __repr__(self):
        return self.__str__()


color1 = Color(100, 200, 90)
color2 = Color(150, 100, 220)
print("Цвет 1:",color1)
print("Цвет 2:",color2)
color_summ = color1+color2
print("Сумма цветов:",color_summ)
color_sub = color1 - color2
print("Разность цветов:",color_sub)
colors = [color1, color2, color_summ, color_sub]
print("Список цветов:", colors)