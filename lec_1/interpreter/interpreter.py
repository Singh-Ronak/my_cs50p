# input
str = input("Expression: ").strip().split(sep=' ')
x = int(str[0])
y = str[1]
z = int(str[2])

match y:
    case '/':
        print(f'{x/z:.1f}')
    case '*':
        print(f'{x*z:.1f}')
    case '-':
        print(f'{x-z:.1f}')
    case '+':
        print(f'{x+z:.1f}')
