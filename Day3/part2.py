def main():
    with open("Day3/input.txt", "r") as file:
        lines = file.readlines()

    rows = len(lines)
    cols = len(lines[0].strip())
    map = [[False for _ in range(rows)] for _ in range(cols)]
    for i in range(rows):
        line = lines[i].strip()
        for j in range(cols):
            map[i][j] = line[j] == '#'

    total = 0
    for i in range(rows):
        for j in range(cols):
            if map[i][j]:
                for k in range(i+1, rows):
                    for l in range(0, j+1):
                        if map[k][l]:
                            xdiff = k - i
                            ydiff = l - j
                            if i - ydiff >= rows or k - ydiff >= rows or j + xdiff >= cols or l + xdiff >= cols:
                                continue
                            if map[i - ydiff][j + xdiff] and map[k - ydiff][l + xdiff]:
                                total += 1

    print(total)
    
main()