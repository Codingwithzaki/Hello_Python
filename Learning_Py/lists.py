#basics of lists
names = ['john', 'adil', 'sarah', 'harry','adnan']
names[0] = 'jon'
print(names)
print(names[0])
print(names[2:])
print(names[2:4])

# find the largest number in lists

numbers= [10, 20, 3, 45, 5, 7,77]
max = numbers[0]
for number in numbers:
    if number > max:
        max = number
print(max)        
    
# method in lists

list =[1, 2, 5, 8, 9, 10, 16]
list.sort()
print(list)
list.reverse()
print(list)
list.append(20)
print(list)
list.clear()
print(list)
list.insert(0,3)
print(list)

