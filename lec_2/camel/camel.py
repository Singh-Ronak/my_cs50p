# user input in camelCase
camel = input("camelCase: ").strip()
for c in camel:
    if c.isupper():
        s = c.lower()
        camel = camel.replace(c, "_"+s)

sc_text = camel
# output in snake_case
print("snake_case:",sc_text)
