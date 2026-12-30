from PIL import Image, ImageOps
import sys

def main():
    # conditions
    if check_args(sys.argv):
        inp = sys.argv[1]
        out = sys.argv[2]
    check_input(inp)
    check_output(out)
    check_for_same_extension(inp, out)
    img = file_exist(inp) # img -- image handle
    shirt = Image.open("shirt.png")
    # then
    generate(img, out, shirt)


    


def check_args(args):
    if len(args) > 3: sys.exit("Too many command-line arguments")
    elif len(args) < 3: sys.exit("Too few command-line arguments")
    return True

def check_input(f):
    if f.endswith(".jpg") or f.endswith(".jpeg") or f.endswith(".png"):
        return
    else: sys.exit("Invalid input")

def check_output(f):
    if f.endswith(".jpg") or f.endswith(".jpeg") or f.endswith(".png"):
        return
    else: sys.exit("Invalid output")

def check_for_same_extension(inp, out):
    if inp.strip()[-4:] == out.strip()[-4:]: return
    else: sys.exit("Input and output have different extensions")

def file_exist(inp):
    try:
        img = Image.open(inp)
        return img
    except FileNotFoundError:
        sys.exit("Input does not exist")


def generate(img, out, shirt):
    resized_img = ImageOps.fit(img, size=shirt.size)
    resized_img.paste(shirt,(0,0), shirt)
    resized_img.save(out)
    sys.exit()


if __name__ == "__main__":
    main()
