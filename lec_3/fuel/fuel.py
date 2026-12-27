def main():
    fuel = get_input("Fraction: ")
    print(evaluate(round(fuel,2)*100))

def evaluate(n):
    if n>=99:
        return 'F'
    elif n<=1:
        return 'E'
    return str(int(n))+'%'


def get_input(prompt):
    while True:
        f = input(prompt).strip().split("/")
        try:
            x = int(f[0])
            y = int(f[1])
        except ValueError:
            pass
        else:
            if 0 <= x <= y and check(x, y):
                return x/y

def check(x, y):
    while True:
        try:
            per = x/y
            return True
        except ZeroDivisionError:
            return False


main()
