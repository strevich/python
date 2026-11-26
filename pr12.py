# Задание 1
# a = input()
# chisla = tuple(int(x) for x in a.split())
# summa = 0
# for num in chisla:
#     if num % 2 != 0:
#         summa += num ** 2
# print(summa)

# Задание 2
import sys
#n = int(input())
#students = []
#for i in range(n):
#    line = input()
#    group, fio = line.split(maxsplit=1)
#    last_name, first_name, patronymic = fio.split()
#    students.append((group, last_name, first_name, patronymic))
#students.sort()
#for group, last_name, first_name, patronymic in students:
#    initials = f"{first_name[0]}.{patronymic[0]}."
#    print(f"{group}\t{last_name} {initials}")
# Задание 3
#with open('lines.txt', 'r', encoding='utf-8') as file:
#    lines = [line.strip() for line in file]
#lines.sort(key=lambda x: (-len(x), x))
#for line in lines:
#    print(line)
# Задание 4
#n = int(input())
#dns_db = {}
#for _ in range(n):
#    line = input()
#    domain, ip = line.split('\t')
#    dns_db[domain.strip()] = ip.strip()
#url = input().strip()
#if url.startswith("https://"):
#    url = url[len("https://"):]
#elif url.startswith("http://"):
#    url = url[len("http://"):]
#if "/" in url:
#    target_domain = url.split("/", 1)[0]
#else:
#    target_domain = url
#if target_domain in dns_db:
#    print(dns_db[target_domain])
#else:
#    print("Domain not found =(")
# Задание 5
import sys
print(*sys.stdin.read().split(), sep='\n')

