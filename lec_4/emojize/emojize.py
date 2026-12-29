import emoji as em

def main():
    emoji = input("Input: ")
    print("Output:", em.emojize(emoji, language='alias'))

if __name__ == "__main__":
    main()
