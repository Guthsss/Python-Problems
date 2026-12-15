string = "red yellow fox bite orange goose beeeeeeeeeeep"
vowels = 'aeiou'
contador = 0

for i in vowels:
    contador += string.count(i)

print(contador)