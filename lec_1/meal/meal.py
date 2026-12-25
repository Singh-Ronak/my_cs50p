#main function
def main():
    time = input("what time is it? ").strip()
    f_t = convert(time) # f_t time in float type
    if 7.0<= f_t <=8.0:
        print("breakfast time")
    elif 12.0<= f_t <=13.0:
        print("lunch time")
    elif 18.0<= f_t <=19.0:
        print("dinner time")


def convert(time):
    t = time.split(sep=':')
    h = float(t[0])
    # if time in 12-hour format
    if t[1].endswith(('a.m.', 'p.m.')):
        if t[1].endswith('p.m.') and h != 12.0 :
            h = h + 12
        m = (t[1].split(sep=' '))[0] # separating a.m. p.m. from minutes
        m = float(m)/60
    else:
        m = float(t[1])/60

    return h+m # time in float




if __name__ == "__main__":
    main()
