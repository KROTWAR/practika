num = int(input("Введите число:"))
current_nums = [*range(5, 10), *range(17, 38), *range(78, 88)]

while True:
    for i in range(1, num + 1):
        if i in current_nums:
            continue
        else:
            print(i)
    break

