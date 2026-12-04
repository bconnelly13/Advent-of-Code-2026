def testSubstr(substr, remaining):
    if len(remaining) < 1:
        return True

    substrIndex = 0
    remainingIndex = 0
    while remainingIndex < len(remaining):
        sChar = substr[substrIndex]
        rChar = remaining[remainingIndex]
        if rChar != "?":
            if sChar == "?":
                substr[substrIndex] = rChar
            else:
                if sChar != rChar:
                    return False

        substrIndex += 1
        substrIndex %= len(substr)
        remainingIndex+=1

    return True

def main():
    with open("Day4/input.txt", "r") as file:
        lines = file.readlines()

    total = 0
    for line in lines:
        line = line.strip()
        currLen = 1
        while True:
            substr = list(line[:currLen])
            remaining = list(line[currLen:])
            passes = testSubstr(substr, remaining)
            if passes:
                total += len(substr)
                break
            currLen+=1

    print(total)
main()