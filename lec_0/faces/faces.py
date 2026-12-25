# main function
def main():
    # mess = message
    mess = input("Enter message: ")
    mess = convert(mess)
    print(mess)

# convert function
def convert(to):
    # unicodes for emojis from unicode.org and converted with web search to python format
    smile = "\U0001F642"
    frown = "\U0001F641"
    to = to.replace(':)', smile)
    to = to.replace(':(', frown)
    return to

main()
