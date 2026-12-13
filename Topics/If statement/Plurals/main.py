number = int(input())
word = input()

# write a condition for plurals
if number == 0 or number > 1:
    print(f'{number} {word}s')
else:
    print(number, word)