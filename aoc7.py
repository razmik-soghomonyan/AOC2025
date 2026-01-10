from collections import defaultdict

def find_splitters(line: str, sought: str) -> set[int]:
    start = 0
    positions = set()
    while True:
        idx = line.find(sought, start)
        if -1 == idx:
            break
        positions.add(idx)
        start += len(sought)
    return positions


def part1():
    with open("test.txt", "r") as f:
        content = f.read().splitlines()
        startpoint = content[0].find('S')
        valid_indices = list(True for _ in content[0])
        beams = defaultdict(int)
        beams[startpoint] += 1
        splits = 0
        realities = 1
        for line in content[1:]:
            positions = set()
            splitters = find_splitters(line, '^')
            for s in splitters:
                if s in beams and valid_indices[s]:
                    splits += 1
                    valid_indices[s] = False
                    positions.add(s - 1)
                    positions.add(s + 1)
            for b in beams:
                if valid_indices[b]:
                    beams[b] += 1
            for pos in positions:
                valid_indices[pos] = True
                realities += 1
                beams[pos] += 1
        tot = 0
        for b in beams:
            tot += beams[b]
            
        return splits

           

def part2():
    with open("aoc7.txt", "r") as f:
        content = f.read().splitlines()
        oncomming_rays = [1 if 'S' == x else 0 for x in content[0]]
        outgoing_rays = [0 for _ in oncomming_rays]
        rays = [[0 for _ in content[0]] for _ in content]
        rays[0] = [1 if 'S' == x else 0 for x in content[0]]
        for i, line in enumerate(content[1:], start=1):
            for (j, ch) in enumerate(line):
                if '.' == ch:
                    rays[i][j] += rays[i-1][j]
                elif '^' == ch:
                    rays[i][j+1] += rays[i-1][j]
                    rays[i][j-1] += rays[i-1][j]
        
        # max_digits = len(str(max(rays[-1])))
        # for line in rays:
        #     for num in line:
        #         print(f"{num:^{max_digits+2}}", end="")
        #     print()
        return(sum(rays[-1]))


if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")