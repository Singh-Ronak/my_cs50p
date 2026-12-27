month = {
    'January': 1, 'Feburary': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12
}
def main():
    mdy = get_input("Date: ")   # mdy mm-dd-yyyy
    ymd = change_format(mdy)   # ymd yyyy-mm-dd
    get_output(ymd)


def get_input(prompt):
    while True:
        date = input(prompt)
        if is_valid(date):
            return date

def is_valid(mdy):
    if '/' in mdy:
        return check_t1(mdy)
    elif ',' in mdy:
        return check_t2(mdy)
    return False

def check_t1(mdy):
    if t1(mdy) != -1:
        [m, d, y] = t1(mdy)
        return 0<m<13 and 0<d<32 and len(str(y)) == 4 and y > 0
    return False

    
def check_t2(mdy):
    if t2(mdy) != -1:
        [m, d, y] = t2(mdy)
        return m in month and 0<d<32 and len(str(y)) == 4 and y > 0
    return False

def change_format(mdy):
    if '/' in mdy:
        return change_t1(mdy)
    return change_t2(mdy)


def change_t1(mdy):
    [m, d, y] = t1(mdy)
    return [y, m, d]

def change_t2(mdy):
    [m, d, y] = t2(mdy)
    return [y, month[m], d]

def t1(mdy):
    mdy = mdy.split("/")
    try:
        m = int(mdy[0])
        d = int(mdy[1])
        y = int(mdy[2])
        return [m, d, y]
    except ValueError:
        return -1


def t2(mdy):
    mdy = mdy.split(",")
    try:
        m = (mdy[0].split(" "))[0].title()
        d = int((mdy[0].split(" "))[1])
        y = int(mdy[1])
        return [m, d, y]
    except ValueError:
        return -1

def get_output(ydm):
    print(ydm[0],f"{ydm[1]:02}",f"{ydm[2]:02}",sep="-")
main()
