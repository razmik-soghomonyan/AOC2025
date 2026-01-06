import sys

def main():
    fn = sys.argv[1]
    lines = sum(1 for _ in open(fn, "r"))
    print(lines)


if __name__ == "__main__":
    main()