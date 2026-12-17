scores = input().split()
incorrect = 0
correct = 0
for score in scores:
    if score == "C":
        correct += 1
    elif score == 'I':
        incorrect += 1
        if incorrect == 3:
            break
if incorrect >= 3:
    print("Game over")
else:
    print("You won")
print(correct)
# put your python code here