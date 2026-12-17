sum=0
for a in range(1,150):
    sum += a**5
    for b in range(1,150):
        sum += b**5
        for c in range(1,150):
            sum += c**5
            for d in range(1,150):
                sum += d**5
                for x in range(1,150):
                    if sum==x**5:
                        print(a, b, c, d)