def main():
    with open("Day2/input.txt", "r") as file:
        line = file.readline().strip()

    with open("Day2/testanswer1.txt", "r") as file:
        answer = int(file.readline().strip())

    currIndex = 0
    colors = ["r", "o", "y", "g", "b", "v"]
    instructions = list(line)
    total = 0
    for instr in instructions:
        ind = colors.index(instr)
        diff = ind - currIndex
        if diff <= 0:
            diff += len(colors)
        total += diff
        currIndex = ind

    print(total)
    print(total == answer)
main()