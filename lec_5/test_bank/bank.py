def main():
    greet = input("Greeting: ")
    greeting = greet.lower().strip()
    print(f"${value(greeting)}")

def value(greeting):
    if greeting.find('hello',0,5) == 0:
        return 0
    elif greeting.startswith('h'):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()
