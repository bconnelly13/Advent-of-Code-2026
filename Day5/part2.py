from collections import deque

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

    stack = deque()
    stack.append(0)
    nums = set()
    visited = set()
    while stack:
        num = stack.pop()
        if num in visited:
            continue
        for button in buttons:
            res = performOp(num, button)
            if res < 10000:
                stack.append(res)
                if res not in nums:
                    nums.add(res)
        visited.add(num)

    total = sum(nums)
    print(total)


main()