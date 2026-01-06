def part1():    
    with open("aoc3.txt", "r") as f:
        sum = 0
        for line in f:
            line = line.strip()
            first = line[0]
            second = line[1]
            idx = 0
            for (i, digit) in enumerate(line[1:-1], start=1):
                if digit > first:
                    first = digit
                    idx = i
                    second = line[idx+1]
                elif digit > second:
                    second = digit
            if line[-1] > second:
                second = line[-1]
            sum += int(first + second)
                
        return sum

def part2():
    with open("aoc3.txt", "r") as f:
        sum = 0
        for line in f:
            line = line.strip()
            largest = list(range(12))
            l = len(line)
            for (i, digit) in enumerate(line):
                left = l-i
                min_allowed_idx = max(12-left, 0)
                for (j, idx) in reversed(list(enumerate(largest[min_allowed_idx:], start=min_allowed_idx))):
                    if i > idx and digit > line[idx]:
                        largest[j] = i
                        largest[j+1:] = range(i+1, i+1+len(largest)-(j+1))
            
            res = ""
            for v in largest:
                res += line[v]
            #print(res)
            sum += int("".join(res))
           

                
        return sum




if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")
