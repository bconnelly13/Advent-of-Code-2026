def main():
    with open("Day1/input.txt", "r") as file:
        lines = file.readlines()

    with open("Day1/testanswer1.txt", "r") as file:
        answer = int(file.readline().strip())

    map = {}
    for line in lines:
        tmp = int(line.strip())
        if map.get(tmp):
            map[tmp] += 1
        else:
            map[tmp] = 1

    sorted_map = sorted(map.items(), key=lambda item: item[1], reverse=True)
    myAnswer = sorted_map[0][0] * sorted_map[1][0] * sorted_map[2][0]
    print(myAnswer)
    print(myAnswer == answer)


main()