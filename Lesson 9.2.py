x = int(input("Enter a number: "))
count = 0

for y in range(1, x + 1):
    if x % y == 0:
        print(y)
        count = count + 1

print("Number of divisors:", count)

if count == 2:
    print("It is a prime number")
else:
    print("It is not a prime number")