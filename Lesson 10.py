counter3 = 0
counter5 = 0
counter35 = 0

for number in range(1, 101):

    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
        counter35 +=1

    elif number % 3 == 0:
        print("Fizz")
        counter3 +=1

    elif number % 5 == 0:
        print("Buzz")
        counter5 +=1

    else:
        print(number)

print("Multiples of 3:", counter3)
print("Multiples of 5:", counter5)
print("Multiples of 3 and 5:", counter35)