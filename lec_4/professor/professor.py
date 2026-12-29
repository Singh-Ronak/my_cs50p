import random

def main():
    n = get_level()
    sc = generate_level(n)
    print("Score:", sc)


def get_level():
    while True:
        try:
            n = int(input("Level: "))
            if n in [1,2,3]: return n
        except ValueError:
            pass


def generate_level(n):
    score = 0
    for _ in range(10):
        x = generate_integer(n)
        y = generate_integer(n)
        if answer(x, y): score +=1
    return score

def generate_integer(n):
    if n == 1: l_l, u_l = 0, 9
    elif n ==2: l_l, u_l = 10, 99
    else: l_l, u_l = 100, 999
    return random.randint(l_l,u_l)

def answer(x, y):
    tries = 3
    while tries!=0:
        ans = get_input(f"{x} + {y} = ")
        if (x+y) == ans: return True
        print("EEE")
        tries -= 1
    print(f"{x} + {y} = {x+y}")

def get_input(prompt):
    while True:
        try:
            a = int(input(prompt))
            return a
        except ValueError:
            return -1
if __name__ == "__main__":
    main()
