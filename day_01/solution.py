import math
from collections import Counter

if __name__ == "__main__":
    path = 'input.txt'

    with open(path, 'r') as f:
        data = [int(line) for line in f]

    counter = Counter(data)

    data_sorted = counter.most_common()

    # Part 1
    print(math.prod(v for v,_ in data_sorted[:3]))

    # Part 2
    print(math.prod(v for v,_ in data_sorted[-3:]))
