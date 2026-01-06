def ranges_intersect(r1, r2):
    # Check if ranges overlap (inclusive of endpoints)
    return r1[0] <= r2[1] and r2[0] <= r1[1]

def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not ranges:
        return []
    
    # Sort by start value, then by end value
    ranges.sort(key=lambda x: (x[0], x[1]))
    
    merged = [ranges[0]]
    
    for current_start, current_end in ranges[1:]:
        last_start, last_end = merged[-1]  # Look at the last merged range
        
        if ranges_intersect((last_start, last_end), (current_start, current_end)):
            # They overlap, merge them
            merged[-1] = (last_start, max(last_end, current_end))
        else:
            # No overlap, add as new range
            merged.append((current_start, current_end))
    
    return merged

def count_integers():
    with open("aoc5.txt", "r") as f:
        ranges = [] 
        while (line := f.readline()) != "\n":
            start, stop = line.strip().split('-')
            start = int(start)
            stop = int(stop)
            ranges.append((start, stop))
        
        merged = merge_ranges(ranges)
        count = 0
        print("Original ranges:", ranges)
        print("Merged ranges:", merged)
        
        for m in merged:
            count += m[1] - m[0] + 1
        
        return count

if __name__ == "__main__":
    print(f"count = {count_integers()}")