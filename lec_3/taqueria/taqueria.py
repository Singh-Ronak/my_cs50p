menu = {
    'Baja Taco': 4.25,
    'Burrito': 7.5,
    'Bowl': 8.5,
    'Nachos': 11.0,
    'Quesadilla': 8.5,
    'Super Burrito': 8.5,
    'Super Quesadilla': 9.5,
    'Taco': 3.0,
    'Tortilla Salad': 8.0
}
def main():
    bill = 0.00
    while True:
        item_price = get_input("Item: ")
        if item_price == None: break
        bill += item_price
        print(f"Total: ${bill:.2f}")

def get_input(prompt):
    while True:
        try:
            item = input(prompt).strip().title()
        except EOFError:
            print()
            break
        else:
            if item in menu:
                return menu[item]



main()
