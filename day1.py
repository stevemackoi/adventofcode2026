from collections import Counter
import math

def part1():

    with open("day1.txt", "r") as f:
        words = (f.read())
        common = Counter(words.split()).most_common(3)

        list = []
        for k,v in common:
            list.append(int(k))
        total = math.prod(list)
        print(total)


def part2():
    with open("day1.txt", "r") as f:
        words = (f.read())
        common = words.split()
        rev = (Counter(reversed(common)).most_common())
        least = (rev[-3:])
        
        list = []
        for k,v in least:
            list.append(int(k))
        total = math.prod(list)
        print(total)

part2()