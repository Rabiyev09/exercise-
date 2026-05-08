# Exercise 1
a = 179
b = 971
c = (a**2 + b**2) ** 0.5
print(c)

# Exercise 2
v = int(input())
t = int(input())
print((v * t) % 109)

# Exercise 3
n = int(input())
print(n % 10)

# Exercise 4
n = int(input())
print(n // 10)

# Exercise 5
n = int(input())
print(n + 2 - (n % 2))

# Exercise 6

# Exercise 7
N = int(input())
hours = (N // 60) % 24
minutes = N % 60
print(hours, minutes)

# Exercise 8
N = int(input())
hours = (N // 3600) % 24
minutes = (N % 3600) // 60
seconds = N % 60
print(f"{hours}:{minutes:02d}:{seconds:02d}")

# Exercise 9
# a = int(input())
# b = int(input())
# temp = a
# a = b
# b = temp
# print(a, b)

# Exercise 10
# a = int(input()) 
# b = int(input())
# a = a + b
# b = a - b
# a = a - b
# print(a, b)

# Exercise 11
n = int(input())
# Начало в 10:00 = 600 минут от полуночи
start_minutes = 10 * 60
# Длительность урока 55 минут
lesson_duration = 55
# Считаем время окончания в минутах
end_minutes = start_minutes
for i in range(1, n + 1):
    end_minutes += lesson_duration
    if i < n:  # после последнего урока перерыв не нужен
        if i % 2 == 1:  # нечетный урок — перерыв 15 мин
            end_minutes += 15
        else:  # четный урок — перерыв 25 мин
            end_minutes += 25
hours = end_minutes // 60
minutes = end_minutes % 60
print(f"{hours}:{minutes:02d}")

# Exercise 12
A = int(input())  # тенге
B = int(input())  # тиын
N = int(input())  # количество баурсаков
total_tyin = A * 100 * N + B * N
tenge = total_tyin // 100
tyin = total_tyin % 100
print(tenge, tyin)

# Exercise 13
# Ввод первого момента времени
h1 = int(input())
m1 = int(input())
s1 = int(input())
# Ввод второго момента времени
h2 = int(input())
m2 = int(input())
s2 = int(input())
# Переводим всё в секунды
seconds1 = h1 * 3600 + m1 * 60 + s1
seconds2 = h2 * 3600 + m2 * 60 + s2
difference = seconds2 - seconds1
print(difference)

# Exercise 14
n = int(input())
k = int(input())
if k % n == 0:
    print(0)
else:
    print(n - (k % n))

# Exercise 15
h = int(input())
a = int(input())
b = int(input())

if h <= a:
    print(1)
else:
    # (h - a) метров нужно преодолеть за полные циклы (день+ночь)
    # Каждый полный цикл дает прогресс (a - b) метров
    days = (h - a + (a - b - 1)) // (a - b) + 1
    print(days)

# Exercise 16
n = int(input())
m = int(input())
if n % m == 0 or m % n == 0:
    print(1)
else:
    print(0)