from functools import reduce
import operator

class InvalidCommand(Exception):
    pass

def part1():
    with open("aoc6.txt", "r") as f:
        content = f.read().splitlines()
        operations = content[-1].split()
        tot = 0
        columns = len(content[0].split())
        rows = len(content)
        for (column, op) in zip(range(columns), operations):
            col = [int(content[row].split()[column]) for row in range(rows - 1)]
            match op:
                case '*':
                    tot += reduce(operator.mul, col)
                case '+':
                    tot += reduce(operator.add, col)
                case _:
                    raise InvalidCommand(f"{op} is not supported")
        return tot

def part2():
    with open("aoc6.txt", "r") as f:
        content = [line.replace('\n', " ") for line in f]
        operations = list(reversed(content[-1].split()))
        tot = 0
        nums = []
        for cols in zip(*content[:-1]):
            
            if all(' ' == x for x in cols):
                op = operations.pop()
                match op:
                    case '*':
                        tot += reduce(operator.mul, nums)
                    case '+':
                        tot += reduce(operator.add, nums)
                    case _:
                        raise InvalidCommand(f"{op} is not supported")
                nums = []
                continue
            nums.append(int("".join(cols)))
            
       
        return tot

if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")