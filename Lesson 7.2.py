from random import randint

rolls = 0

while True :
    d1 = randint(1,6)
    d2 = randint(1,6)

    rolls = rolls + 1

    print("Roll a number:", rolls)
    print("Dice 1:", d1)
    print("Dice 2:", d2)

    if d1 == d2:
        print("Both dice have same number")
        print("The matching number is:", d1)
        print("Number of rolls needed", rolls)
        break