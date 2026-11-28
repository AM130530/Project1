sentence = input("Enter a sentence")
letter = input("Enter a letter")

counter = 0

for x in sentence:
    if x == letter:
        counter += 1

print(counter)