def get_subgrid(grid, y, x, rows, cols):
    x_start = max(0, x - 1)
    x_end = min(x + 2, cols)
    y_start = max(0, y - 1)
    y_end = min(y + 2, rows)   

    return ''.join([row[x_start:x_end] for row in grid[y_start:y_end]])

def print_grid(grid):
    for row in grid:
        print(row)

def part1():
    with open("aoc4.txt", "r") as f:
        grid = f.read().splitlines()
        rows = len(grid)
        cols = len(grid[0])
        total = 0
        for row in range(rows):
            for col in range(cols):
                sub = get_subgrid(grid, row, col, rows, cols)
                count = sub.count('@') - 1 if grid[row][col] == '@' else float("inf")
                
                total += 1 if count < 4 else 0

        return total

def part2():
    with open("aoc4.txt", "r") as f:
        grid = f.read().splitlines()
        rows = len(grid)
        cols = len(grid[0])
        total = 0
        removed = True
        while removed:
            removed = False
            for row in range(rows):
                for col in range(cols):
                    sub = get_subgrid(grid, row, col, rows, cols)
                    count = sub.count('@') - 1 if grid[row][col] == '@' else float("inf")

                    if count < 4:
                        total += 1
                        grid[row] = grid[row][:col] + '.' + grid[row][col+1:]
                        removed = True
        #print_grid(grid)
    
    return total
        
if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")        