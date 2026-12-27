groc_list = {} # global variable

def main():
    while True:
        item = get_input()      # func to get_input and stop with EOFError ctrl+d
        if item==None: break    # break out of this loop at ctrl+d
        add_to_list(item)       # func to add item to the groc_list

    print_list()                #func to print result in desired output

# input function
def get_input():
    while True:
        try:
            return input().upper()
        except EOFError:
            print()
            return None

# groc_list editor function
def add_to_list(item):
    if item not in groc_list:
        groc_list[item] = 1
    else:
        groc_list[item] += 1

# printing function for the desired output
def print_list():
    for it in sorted(groc_list):
        print(groc_list[it], it)


# calling main to start the program
main()
