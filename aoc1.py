MAX = 100

def part1():
    curr = 50
    with open("aoc1_part1.txt", "r") as f:
        occ = 0
        for line in f:
            line = line.strip()  # Remove newline and whitespace
            if line.startswith('R'):
                curr = (curr + int(line[1:])) % MAX
            elif line.startswith('L'):
                curr = (curr - int(line[1:])) % MAX
                  
            if curr == 0:
                occ += 1

    return occ

def part2():
    curr = 50
    with open("aoc1_part2.txt", "r") as f:
        occ = 0
        for line in f:
            val = int(line[1:])

            rotations = val // MAX
            occ += rotations

            if line.startswith('R'):
                inter = curr + (val - rotations*MAX)
                val = val
            elif line.startswith('L'):
                inter = curr - (val - rotations*MAX)
                val = -val
                
            if (inter > MAX or inter < 0) and curr != 0:
                occ += 1
            
            curr = (curr + val) % MAX
            
            if curr == 0:
                occ += 1
        return occ

if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")
            