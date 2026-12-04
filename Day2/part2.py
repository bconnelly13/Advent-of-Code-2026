def main():
    with open("Day2/input.txt", "r") as file:
        line = file.readline().strip()

    currIndex = 0
    colors = ["r", "o", "y", "g", "b", "v"]
    instructions = list(line)

    map = {}
    for instr in instructions:
        if map.get(instr):
            map[instr] += 1
        else:
            map[instr] = 1

    print(map)

    total = 0
    while len(map) > 0:
        newIndex = currIndex
        while colors[newIndex] not in map:
            newIndex -= 1
            newIndex %= 6
        diff = (newIndex - currIndex) % 6
        if diff == 0: diff = 6
        total += diff 
        currIndex = newIndex
        total += max((map[colors[currIndex]] - 1) * 6, 0)
        map.pop(colors[currIndex])
        
        

    print(total)
main()