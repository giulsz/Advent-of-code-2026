INPUT = []

with open("day1_input", "r") as f:
    INPUT = f.read().splitlines()

def common(input_list, bin):
    count = {}
    for el in input_list:
        if el in count:
            count[el] += 1
        else:
            count[el] = 1
    if bin==0:
        result = sorted(count, key=count.get, reverse=False)[:3]
    elif bin==1:
        result = sorted(count, key=count.get, reverse=True)[:3]
    else:
        print("idiota, leggi")
    return result

def multiply_list(input_list):
    rv = 1
    for el in input_list:
        rv *= int(el)
    return rv

def main():
    bin = input("0 per meno comune, 1 per più comune: ")
    moschettieri = common(INPUT, int(bin))
    print("chosen common elementis: ", moschettieri)
    papa = multiply_list(moschettieri)
    print("moltiplicazione: ", papa)

if __name__ == "__main__":
    main()