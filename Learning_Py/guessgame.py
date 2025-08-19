secret_number = 9
guess_count = 0
count_limit = 3

while guess_count < count_limit:
    guess = int(input('Guess : '))
    guess_count += 1
    if guess == secret_number:
        print('You Win')
        break
else:
    print('Sorry you failed')    
    
