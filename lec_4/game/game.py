from random import randint
def main():
    n = get_input("Level: ")
    num = randint(1,n)
    guess(num)

def get_input(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val > 0: return val
        except ValueError:
            pass

def guess(n):
    while True:
        g = get_input("Guess: ")
        if g > n: print("Too Large!")
        elif g < n: print("Too small!")
        else:
            print("Just right!")
            break

if __name__ == "__main__":
    main()
