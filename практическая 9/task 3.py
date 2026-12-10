price = int(input("Цена: "))
coins = 0
nominals = [25, 10, 5, 1]

while price > 0:
    for coin in nominals:
        if price >= coin:
            price -= coin
            coins += 1
            break
print(f"монет {coins}")