def performOp(val, op):
    if len(op) == 1:
        return val * 10 + int(op)
    elif op[0] == "*":
        return val * int(op[1])
    elif op[0] == "/":
        return val // int(op[1])
    elif "->" in op:
        init = op[0]
        new = op[3]
        return int(str(val).replace(init, new))
    elif op == "oct":
        return int(format(val, 'o'))
    elif op == "bksp":
        return val // 10
    

def main():
    with open("Day5/input.txt", "r") as file:
        line = file.readline()

    buttons = line.strip().split(" ")
    for i in range(len(buttons)):
        buttons[i] = buttons[i].strip("[]")

    nums = set()
    for i in range(len(buttons)):
        for j in range(len(buttons)):
            for k in range(len(buttons)):
                res = performOp(performOp(performOp(0, buttons[i]), buttons[j]), buttons[k])
                if res not in nums:
                    nums.add(res)

    total = sum(nums)
    print(total)

main()