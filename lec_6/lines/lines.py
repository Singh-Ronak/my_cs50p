import sys

def main():
    count = check_arg(sys.argv)
    print(count)


def check_arg(args):
    if len(args) < 2:
        sys.exit("Too few command-line arguments")
    elif len(args) > 2:
        sys.exit("Too many command-line arguments")
    else:
        return check_py(args[1])

def check_py(filename):
    if filename.rstrip().endswith(".py"):
        return use_file(check_file(filename))
    else:
        sys.exit("Not a Python file")

def check_file(filename):
    try:
        file = open(filename)
    except FileNotFoundError:
        sys.exit("File does not exist")
    return file

def use_file(f): # f is file reader
    line_count = 0
    for line in f:
        l = line.lstrip()
        if l .startswith("#"):
            pass
        elif len(l) == 0:
            pass
        else:
            line_count += 1
    f.close()
    return line_count


if __name__ == "__main__":
    main()
