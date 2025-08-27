import json
import sys

def main():
    data = sys.stdin.read().strip()

    env = dict()

    env["x"] = 10
    env["v"] = 5
    env["i"] = 1
    env["author"] = '"Marius Spill"'

    data_dict = json.loads(data)
    for datak in data_dict:
        if datak == "Identifier":
            try:
                print(env[data_dict[datak]])
            except:
                print("Error: variable not declared. Errorcode: 1")
                return 1
        elif datak == "Number":
            number = int(data_dict[datak])
            if number > 2147483647 or number < -2147483648:
                print("Error: number received is greater than 32-bit. Errorcode: 2")
                return 2
            else:
                print(number)
        elif datak == "String":
            string = '"' + data_dict[datak] + '"'
            print(string)
        else:
            print("Error: not recognized datatype. Errorcode: 3")
            return 3

    return 0


if __name__ == "__main__":
    main()