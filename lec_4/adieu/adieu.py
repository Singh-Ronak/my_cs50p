import inflect

p = inflect.engine()
def main():
    names = get_input("Name: ")
    print("Adieu, adieu, to", p.join(tuple(names)))




def get_input(prompt):
    names = []
    while True:
        try:
            name = input(prompt)
            names += [name]
        except EOFError:
            print()
            break
    return names


if __name__ == "__main__":
    main()
