start = int(input("Enter a number"))
finish = int(input("Enter another number"))

for x in range(start, finish + 1):
    if x % 2 == 0:
        print(x)