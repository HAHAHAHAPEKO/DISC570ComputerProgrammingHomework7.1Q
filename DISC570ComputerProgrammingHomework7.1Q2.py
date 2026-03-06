n = 1
total = 0
while True:
    temp = 1/n**2
    if temp > 0.000001:
        total += temp
        n += 1
    else:
        print(total)
        break