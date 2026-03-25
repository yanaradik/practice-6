def del_100():
    b = input("Введите число: ")
    if b.isdigit():
        b = int(b)
        if b == 0:
            print("Ошибка! На ноль делить нельзя")
        else:
            print('100 /', b, '=', 100 / b)
    else:
        print("Ошибка! Введите корректное число")

del_100()