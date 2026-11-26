a = float(input("Введите переменную а: "))
op = input("Введите знак оператора: ")
b = float(input("Введите значение b: "))
res = ""

match op:
    case "+":
        res = str(a+b)
    case "-":
        res = str(a-b)
    case "/":
        if b == 0:
            res = "На ноль делить нельзя"
        else:
            res = str(a / b)
    case "*":
        res = str(a * b)
    case "**":
        res = str(a**b)
    case "r":
        res = (a**(1.0/b))
    case "%":
        res = (a%b)
    case "DN":
        if a==0:
            print("А не может быть равно нулю")
        else:
            c=float(input("Введите коэффицент C:"))
            d=b**2 - 4*a*c
            if d<0:
                print("Корней Корнеевич в яме")
            else:
                x1 = (-b + d**0.5)/(2*a)
                x2 = (-b-d**0.5)/(2*a)
            res = (f'Корни уравнения: x1={x1}, x2={x2}')
print(res)