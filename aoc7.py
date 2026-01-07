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
            
        print(realities)
        return splits

           

def part2():
    pass


if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")