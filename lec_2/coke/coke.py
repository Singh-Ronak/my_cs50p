# main function
def main():
    due = 50 # price of can
    while due > 0:
        coin = take_input(due)
        due -= coin
    print_owed(due)

# print the amount due
def print_due(d):
    print("Amount Due: ", d, sep ="")

# print the change owed
def print_owed(owe):
    print("Change Owed: ", -1 * owe, sep="")

# Keep taking input until of right type
def take_input(due):
    while True:
        print_due(due)
        x = int(input("Insert Coin: ").strip())
        if x in [5, 10, 25]:
            return x

main()
