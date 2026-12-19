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




def part2(data:str):
    hmap = {color: False for color in ROAD}

    for color in data:
        hmap[color] = True

    print(hmap)
    prev_color_index = 0
    loss = 0

    for index, color in enumerate("rvbgyo"):
        if hmap[color] == True:
            loss += index - prev_color_index
            prev_color_index = index


    return len(data)*6 - loss


if __name__ == "__main__":
    print(part2(DATA))