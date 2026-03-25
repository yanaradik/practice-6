def check_by_3(n):
    if n % 3 == 0:
        return "Делится на 3"
    else:
        return "Не делится на 3"
num = int(input("Введите число: "))
print(check_by_3(num))