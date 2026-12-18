from input import DATA, TEST_DATA, ROAD


def part1(data: str):
    hmap = {color:index for index, color in enumerate(ROAD)}

    prev = 0
    res = 0
    for color in data:

        if hmap[color] == prev:
            res += 6
        elif hmap[color] > prev:
            res += hmap[color] - prev
        else:
            res += 6 -prev + hmap[color]

        prev = hmap[color]

    return res



if __name__ == "__main__":
    print(part1(DATA))