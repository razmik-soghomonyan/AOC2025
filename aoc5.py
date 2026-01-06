def ranges_contain(ranges, num):
    num = int(num.strip())
    for r in ranges:
        start, stop = r.split('-')
        start = int(start)
        stop = int(stop)
        if num >= start and num <= stop:
            return True
    return False 

def ranges_intersect(r1, r2):
    if r1[0] <= r2[1] and r2[0] <= r1[1]:
        return True

    return False
    
    

def merge_ranges(ranges: list[int]) -> list[int]:
    ranges.sort(key=lambda x: (x[0], x[1]))
    merged = [ranges[0]]
    
    for r in ranges[1:]:
        target = merged.pop()
        if ranges_intersect(target, r):
            merged.append((target[0], max(target[1], r[1])))
        else:
            merged.append(target)
            merged.append(r)
    return merged

def part1():
    with open("aoc5.txt", "r") as f:
        ranges = [] 
        while (line := f.readline()) != "\n":
            start, stop = line.strip().split('-')
            start = int(start)
            stop = int(stop)
            ranges.append((start, stop))
        merged = merge_ranges(ranges)
        count = 0
        #print(merged)
        #print(ranges)
        for m in merged:
            count += m[1]-m[0]+1
        
        return count
        


    return 0




def part2():
    ranges = []
    with open("test.txt", "r") as f:
        while (line := f.readline()) != "\n":
            ranges.append(line.strip())
    
    

if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")        