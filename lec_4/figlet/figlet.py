import sys
from random import choice
from pyfiglet import Figlet

fig = Figlet()

def main():
    if len(sys.argv) != 1:
        check_argv(sys.argv)
    text = input("Input: ")
    f = font(sys.argv)
    fig.setFont(font=f)
    print(fig.renderText(text))


def font(argv):
    if len(argv) == 1:
        return choice(fig.getFonts())
    else:
        return argv[2]
        
def check_argv(argv):
    while len(argv) == 3:
        if (argv[1] == '-f' or argv[1] == '--font') and argv[2] in fig.getFonts():
            return
        else:
            break
    sys.exit("Invalid Usage")
if __name__ == "__main__":
    main()
