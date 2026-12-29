import sys
import requests



def main():
    n = num_bitcoins()
    amount = api_call(n)
    print(f"${amount:,.4f}")

def num_bitcoins():
    if len(sys.argv) == 1:
        sys.exit("Missing command-line argument")
    elif len(sys.argv) == 2:
        try:
            n = float(sys.argv[1])
            return n
        except ValueError:
            sys.exit("Command-line argument is not a number")


def api_call(n):
    my_key = '88dbf6dd2669df70623e70623dc599ff78d80b4b95899e5b5925e463b9721252'
    reply = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey="+my_key)
    obj = reply.json()
    price = obj['data']['priceUsd']
    return n*float(price)


if __name__ == "__main__":
    main()
