import math

class UnionFind():

    def __init__(self):
        self.parents = {}
        self.sets = {}
    
    def add_item(self, item):
        if item not in self.parents:
            self.parents[item] = item
            self.sets[item] = {item}
    
    def find(self, item):
        if self.parents[item] != item:
            self.parents[item] = self.find(self.parents[item])
        
        return self.parents[item]

    def union(self, item1, item2):
        root1 = self.find(item1)
        root2 = self.find(item2)

        if root1 == root2:
            return
        
        if len(self.sets[root1]) < len(self.sets[root2]):
            root1, root2 = root2, root1
        
        for item in self.sets[root2]:
            self.parents[item] = root1

        self.sets[root1].update(self.sets[root2])
        del self.sets[root2]
        
    
    def get_n_largest_sets(self, n=3):
        
        sorted_sets = sorted(
            self.sets.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )

        return [s[1] for s in sorted_sets[:n]]
    
    def __repr__(self):
        r = f"UnionFind(parentss={self.parents!r}\nsets={self.sets!r})"

        return r


def distance(first, second):
    dist_squared = 0
    for a, b in zip(first, second):
        dist_squared += (a-b)*(a-b)
    return math.sqrt(dist_squared)


def closest_pairs_in_order(points):
    n = len(points)
    pairs = []
    
    for i in range(n):
        for j in range(i+1, n):
            dist = distance(points[i], points[j])
            pairs.append((dist, points[i], points[j]))
    
    pairs.sort(key=lambda x: x[0])
    
    
    return pairs

def part1():
    with open("aoc8.txt", "r") as f:
        content = f.read().split()
        content = [tuple(map(int, s.split(','))) for s in content]
        pairs = closest_pairs_in_order(content)

        uf = UnionFind()
        for pair in pairs[:1000]:
            uf.add_item(pair[1])
            uf.add_item(pair[2])
            uf.union(pair[1], pair[2])
        

        largest = uf.get_n_largest_sets(3)
        res = 1
        for l in largest:
            res *= len(l)
        
        return res

def part2():
    with open("aoc8.txt", "r") as f:
        content = f.read().split()
        content = [tuple(map(int, s.split(','))) for s in content]
        pairs = closest_pairs_in_order(content)

        uf = UnionFind()
        for pair in pairs:
            uf.add_item(pair[1])
            uf.add_item(pair[2])
        
        for pair in pairs:
            uf.union(pair[1], pair[2])
            
            if 1 == len(uf.sets):
                return pair[1][0] * pair[2][0]

        

if __name__ == "__main__":
    print(f"part1 = {part1()}")
    print(f"part2 = {part2()}")