from collections import Counter
import math

with open("day1.txt", "r") as f:
    words = (f.read())
    common = Counter(words.split()).most_common(3)

    list = []
    for k,v in common:
        list.append(int(k))
    total = math.prod(list)
    print(total)