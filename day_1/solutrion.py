from input import DATA, TEST_DATA
from collections import Counter
from math import prod


def part1(data:str)->int:
    crates_ids = map(int, data.split("\n"))

    count = Counter(crates_ids)
    top_3 = count.most_common(3)

    res = prod(item[0] for item in top_3)

    return res

def part2(data:str)->int:
    crates_ids = map(int, data.split("\n"))

    count = Counter(crates_ids)
    leas_3 = count.most_common()[:-4:-1]

    res = prod(item[0] for item in leas_3)
    return res

if __name__ == "__main__":
    print(part2(DATA))