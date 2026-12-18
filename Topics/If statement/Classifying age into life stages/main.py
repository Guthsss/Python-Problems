# Read the user's age
age = int(input())

# Check the age and print the corresponding category
if age < 18:
    print("Minor")
elif 18 <= age < 64:
    print("Adult")
else:
    print("Senior")
# TODO: Write your if statement here