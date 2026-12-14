num = int(input('Введите число'))

while num >= 10:
    sum_num = 0
    for  i in str(num):
        sum_num += int(i)
    num = sum_num

print(f'Цифровой корень = {num}')