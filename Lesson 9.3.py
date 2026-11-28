sentence = input("enter a sentence: ")
vowels = consonants = 0
for letter in sentence:
    if letter in "aeiou": vowels += 1
    elif letter in "bcdfghjklmnpqrstvwxyz": consonants += 1
print(vowels, consonants)