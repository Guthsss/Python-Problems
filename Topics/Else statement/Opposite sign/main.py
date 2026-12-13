number = int(input())

if number >= 0:
    number *= -1
    print(number)
    print('The number is negative')
else:
    number = abs(number)
    print(number)
    print('The number is positive')
