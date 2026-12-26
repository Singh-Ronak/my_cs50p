chart = {
    "Apple":130,
    "Avocado":50,
    "Banana":110,
    "Cantaloupe":50,
    "Grapefruit":60,
    "Grapes":90,
    "Honeydew Melon":50,
    "Kiwifruit":90,
    "Lemon":15,
    "Lime":20,
    "Nectarine":60,
    "Orange":80,
    "Peach":60,
    "Pear":100,
    "Pineapple":50,
    "Plums":70,
    "Strawberries":50,
    "Sweet Cherries":100,
    "Tangerine":50,
    "Watermelon":80,
}


def main():
    item = take_input()
    if item != None:
        print("Calories: ", cal(item),sep="")


def take_input():
    item = input("Item: ").strip().title()
    if item in chart:
        return item
    else:
        return None

def cal(i):
    return chart[i]
main()
