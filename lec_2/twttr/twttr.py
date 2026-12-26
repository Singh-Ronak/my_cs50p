# main function
def main():
    # take input
    text = input("Input: ")
    text_c = remove_vowel(text)
    print("Output: ", text_c, sep="")



# vowel removal function
def remove_vowel(t_v): # t_v --> text with vowels
    for ch in t_v:
        if is_vowel(ch):
            t_v = t_v.replace(ch, "")
    return t_v # text with consonants only


# check if character is vowel
def is_vowel(x):
    return x in ['a','e','i','o','u','A','E','I','O','U']

main()
