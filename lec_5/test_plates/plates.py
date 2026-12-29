def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    return length(s) and start_2(s) and num_in_mid(s) and first_num(s) and special(s)

# format max-6 min-2
def length(s):
    if 2 > len(s) or len(s) > 6:
        return False
    return True


# start 2letter
def start_2(s):
    if s[0].isalpha() and s[1].isalpha:
        return True
    return False

# no num in middle
def num_in_mid(s):
    flag = 0
    for ch in s:
        if ch.isdecimal() and flag == 0:
            flag = 1
        elif ch.isalpha() and flag == 1:
            return False

    return True


# first no. used can't be 0
def first_num(s):
    flag = 0
    for ch in s:
        if ch.isdecimal() and flag == 0 and ch != '0':
            flag = 1
        elif ch == '0' and flag == 0:
            return False
    return True

# no special characters
def special(s):
    return s.isalnum()

if __name__ =="__main__":
    main()
