print("f(x) = x^2 /2")
while True:
    try:
        x = int(input("Enter an integer value for f(x): "))
        if x < 1:
            print(" Please enter a positive integer.")
        else:
            break
    except:
        print("Please enter a whole positive number.")

total = 0
for i in range(1,x):
    h1 = (i-1)**2 /2
    h2 = i**2 /2
    area = (h1 + h2) / 2
    total += area

trueValue = x**3/6
error = (trueValue - total)/trueValue * 100
print(f"Your estimated area is {total}")
print(f"The actual area is {trueValue}")
print(f"Error is {error}%")