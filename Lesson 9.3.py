sentence = input("Enter a sentence: ")
vowels = consonants = 0
for letter in sentence:
    if letter in "aeiouAEIOU": vowels += 1
    elif letter in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ": consonants += 1
print("Vowels:", vowels, "Consonants:", consonants)