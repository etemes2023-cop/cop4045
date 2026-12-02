from p1_Temes_Enrique import rnd_gen
from itertools import islice, filterfalse

def gen_rndtup(m):
    generator = rnd_gen(1, -1)
    while True:
        number1 = next(generator) % m
        number2 = next(generator) % m
        a = min(number1, number2)
        b = max(number1, number2)
        yield (a,b)

gen = gen_rndtup(10)
my_lambda = lambda t: t[0] + t[1] < 6
filtered = filterfalse(my_lambda, gen)
for tuple in islice(filtered, 8):
    print(tuple)

gena = rnd_gen(1,-1)
genb = rnd_gen(2, -1)
count = 0
for tuple in zip(gena, genb):
    tuple[0] = gena % 100
    tuple[1] = genb % 100
    if tuple[0] <= tuple[1]:
        print(tuple)
        count += 1
        if count == 8:
            break


