#Задание 1
#def factorial (n):
#    if n ==1:
#        return 1
#    return n * factorial(n-1)
#print(factorial(int(input())))
# Задание 2
def fibonachi (n):
    if(n==1):
        return 0
    elif n==2:
        return 1
    return fibonachi(n-1) + fibonachi(n-2)
print(fibonachi(int(input())))
#Задание 3
#def find_max(lst):
#    if len(lst) == 1:
#        return lst[0]
#    current_max = find_max(lst[1:])
#    if lst[0] > current_max:
#        return lst[0]
#    else:
#        return current_max
#print(find_max(list(map(int, input().split()))))