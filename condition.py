#exercise 1
a = int(input())
b = int(input())
if a > b:
    print(1)
elif b > a:
    print(2)
else:
    print(0)

#excercise 2
x = int(input())
if x > 0:
    print(1)
elif x < 0:
    print(-1)
else:
    print(0)

#exercise 3
year = int(input())
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("YES")
else:
    print("NO")

#exercise 4
a = int(input())
b = int(input())
c = int(input())
if a + b > c and a + c > b and b + c > a:
    print("YES")
else:
    print("NO")

#exercise 5
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
if x1 == x2 or y1 == y2:
    print("YES")
else:
    print("NO")

#exercise 6
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
if abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1:
    print("YES")
else:
    print("NO")

#exercise 7
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
if abs(x1 - x2) == abs(y1 - y2):
    print("YES")
else:
    print("NO")

#exercise 8
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("YES")
else:
    print("NO")

#exercise 9
n = int(input())
if n % 100 == 11 or n % 100 == 12 or n % 100 == 13 or n % 100 == 14:
    print(n, "korov")
elif n % 10 == 1:
    print(n, "korova")
elif n % 10 == 2 or n % 10 == 3 or n % 10 == 4:
    print(n, "korovy")
else:
    print(n, "korov")

#exercise 10
n = int(input())
# Проверяем все возможные комбинации через if
# Билетов60 может быть 0, 1, 2, 3... до n // 60 + 1
# Но без циклов — только перебор вариантов вручную через if
if n <= 10:
    t60 = 0
    t10 = 0
    t1 = n
elif n <= 60:
    # Проверяем: лучше 1 билет на 60 или билеты на 10
    if n * 15 <= 125 and n * 15 <= 440:
        t60 = 0
        t10 = 0
        t1 = n
    elif 125 * ((n + 9) // 10) <= 440:
        t60 = 0
        t10 = (n + 9) // 10
        t1 = 0
    else:
        t60 = 1
        t10 = 0
        t1 = 0
else:
    # n > 60
    t60 = n // 60
    ostatok = n % 60
    
    if ostatok == 0:
        t10 = 0
        t1 = 0
    elif ostatok <= 10:
        if ostatok * 15 <= 125:
            t10 = 0
            t1 = ostatok
        else:
            t10 = 1
            t1 = 0
    else:  
        if ostatok * 15 <= 125 * ((ostatok + 9) // 10):
            t10 = 0
            t1 = ostatok
        else:
            t10 = (ostatok + 9) // 10
            t1 = 0
    # Проверка: может, выгоднее взять лишний билет на 60
    if t60 > 0:
        new_ostatok = n - (t60 - 1) * 60
        new_t10 = (new_ostatok + 9) // 10
        if (t60 - 1) * 440 + new_t10 * 125 < t60 * 440 + t10 * 125 + t1 * 15:
            t60 -= 1
            t10 = new_t10
            t1 = 0
print(t60, t10, t1)

#exercise 11
k = int(input())
m = int(input())
n = int(input())
if n <= k:
    print(2 * m)
else:
    if (2 * n) % k == 0:
        print((2 * n) // k * m)
    else:
        print(((2 * n) // k + 1) * m)