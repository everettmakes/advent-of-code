from collections import Counter
import math

f = open('input.txt').read().splitlines()
print(math.prod([int(item) for item, value in Counter(f).most_common()[-3:]]))