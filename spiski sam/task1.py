prices = [100, 50, 200, 150]
print("Самая дорогая", max(prices))
print("Самая дешевая", min(prices))

average = sum(prices) / len(prices)
print("Средняя цена:", average)

print(*prices, sep=", ")