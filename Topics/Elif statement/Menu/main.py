# The restaurant has just opened so its menu contains only a few options:
#
# pizza: Margherita, Four Seasons, Neapolitan, Vegetarian, Spicy
# salad: Caesar salad, Green salad, Tuna salad, Fruit salad
# soup: Chicken soup, Ramen, Tomato soup, Mushroom cream soup
# If the visitors ask for something that is not on the menu, the program should write "Sorry, we don't have it on the menu".
#
# Input: "pizza"
# Output: "Margherita, Four Seasons, Neapolitan, Vegetarian, Spicy"
#
# Input: "burger"
# Output: "Sorry, we don't have it on the menu"
#
# Sample Input 1:
#
# pizza

pizza = 'Margherita, Four Seasons, Neapolitan, Vegetarian, Spicy'
salad = 'Caesar salad, Green salad, Tuna salad, Fruit salad'
soup = 'Chicken soup, Ramen, Tomato soup, Mushroom cream soup'

option = input()

if option == 'pizza':
    print(pizza)
elif option == 'salad':
    print(salad)
elif option == 'soup':
    print(soup)
else:
    print("Sorry, we don't have it on the menu")