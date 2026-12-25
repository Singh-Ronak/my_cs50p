# Greeting input
greet = input("Greeting: ")

# clean input
greet = greet.lower().lstrip()

# hello
if greet.find('hello',0,5) == 0:
    print("$0")
elif greet.startswith('h'):
    print("$20")
else:
    print("$100")
