# While loop program
i = 1
while i<=5:
    print('*' * i)
    i = i + 1
print('Done')

# fOr loop program
costs = [10, 30, 70]
total = 0

for price in costs:
    total +=price
    print(total)

# Nested loop
# to print F letter using nested loop
numbers = [5, 2, 5, 2, 2]

for x_count in numbers:
    output = ''
    for count in range(x_count):
        output += 'x'
    print(output)

# to print L letter using nested loop
numbers = [1, 1, 1, 1, 5]

for x_count in numbers:
    output = ''
    for count in range(x_count):
        output += 'x'
    print(output)
