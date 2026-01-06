def part1():
    with open("aoc2.txt", "r") as f:
        cont = f.read()
        sum = 0
        for interval in cont.split(","):
            interval = interval.split("-")
            for num in range(int(interval[0]), int(interval[1])+1):
                s = str(num)
                l = len(s)//2
                if s[:l] == s[l:]:
                    sum += num
        return sum


def part2():
    with open("aoc2.txt", "r") as f:
        cont = f.read()
        sum = 0
        for interval in cont.split(","):
            interval = interval.split("-")
            for num in range(int(interval[0]), int(interval[1])+1):
                s = str(num)
                l = len(s)
                token = ""
                for ch in s[:int(l/2)]:
                    token += ch
                    ratio = int(l/len(token))
                    test = token * ratio
                    if test == s:
                        print(test, s, sep='\t')
                        sum += num
                        break
        return sum

if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")
