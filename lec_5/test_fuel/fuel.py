def main():
    fuel = input("Fraction: ")
    frac = convert(fuel)
    print(gauge(frac))


def convert(fraction):
    a = fraction.split("/")
    try:
        x = int(a[0])
        y = int(a[1])
    except ValueError:
        raise ValueError
    else:
        if y == 0: raise ZeroDivisionError
        elif x<0 or y<0 or y<x : raise ValueError
        return int((float(x)/float(y))*100)

# gauge done
def gauge(n):
    if n>=99:
        return 'F'
    elif n<=1:
        return 'E'
    return str(int(n))+'%'


"""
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
"""
if __name__ == "__main__":
    main()
