
from random import sample

bingo = {
    "b": sample(range(1, 16), 5),
    "i": sample(range(16, 31), 5),
    "n": sample(range(31, 46), 5),
    "g": sample(range(46, 61), 5),
    "o": sample(range(61, 76), 5)
}

for kirjain, rivi in bingo.items():
    print(kirjain, rivi)

matriisi = bingo.values()
print(matriisi)

kaannetty = zip(*matriisi)

print("b  i  n  g  o")
for rivi in kaannetty:
    for numero in rivi:
        print(f"{numero:<2}", end=" ")
    print()
