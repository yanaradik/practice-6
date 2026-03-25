def lucky(ticket):
    half = len(ticket) // 2

    first_half = ticket[:half]
    second_half = ticket[half:]

    sum1 = 0
    sum2 = 0

    for a in first_half:
        sum1 += int(a)

    for a in second_half:
        sum2 += int(a)

    return sum1 == sum2
num = input("Введите номер билета: ")
if lucky(num):
    print("Счастливый билет")
else:
    print("Несчастливый билет")