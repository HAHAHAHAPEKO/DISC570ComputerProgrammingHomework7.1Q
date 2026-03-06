while True:
    try:
        x = int(input("Enter a base: "))
        y = int(input("Enter a positive exponent: "))
        if y < 1:
            print("Exponent must be greater than zero.")
        else:
            break
    except ValueError:
        print("Please enter an integer.")

z = str(f'X{x}')
temp = z
answer = x ** y
for i in range(1, y - 1):
    z += temp
print(f'{x}{z} = {answer}')