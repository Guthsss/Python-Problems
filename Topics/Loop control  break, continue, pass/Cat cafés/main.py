number = []
name = []

while True:
    cafe = input().split()

    if (cafe[0] == 'MEOW'):
        break

    number.append(int(cafe[1]))
    name.append(cafe[0])


maior = max(number)
indice = number.index(maior)

print(name[indice])


