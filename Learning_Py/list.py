# To delete the duplicate number from lists

numbers = [2, 2, 2, 3, 3, 4, 5, 6, 7, 7, 8, 9]
uniques = []

for number in numbers:
    if number not in uniques:
        uniques.append(number)
print(uniques)        