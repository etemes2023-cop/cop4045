from p1_Temes_Enrique import rnd_gen
from itertools import islice, filterfalse
from functools import reduce

#Part A
def gen_rndtup(m):
    generator = rnd_gen(1, -1)
    while True:
        number1 = next(generator) % m
        number2 = next(generator) % m
        a = min(number1, number2)
        b = max(number1, number2)
        yield (a,b)

#Part B
gen = gen_rndtup(10)
my_lambda1 = lambda t: t[0] + t[1] < 6
filtered = filterfalse(my_lambda1, gen)
print("\nPart B")
for tuple in islice(filtered, 8):
    print(tuple)

#Part C
gena = rnd_gen(1,-1)
genb = rnd_gen(2, -1)
a = (val % 100 for val in gena)
b = (val % 100 for val in genb)
tuples = zip(a, b)
my_lambda2 = lambda t: t[0] > t[1]
filt = filterfalse(my_lambda2, tuples)
print("\nPart C")
for tuple in islice(filt, 8):
    print(tuple)

#Part D
gend = rnd_gen(1,-1)
my_lambda3 = map(lambda t: t % 100, gend)
filtering = filter(lambda t: t % 13 == 0, my_lambda3)
print("\nPart D")
for num in islice(filtering, 10):
    print(num)

#Part E
gene = gen_rndtup(10)
my_lambda4 = lambda t: t[0]+t[1] >= 5
filters = filter(my_lambda4, gene)
tuples = islice(filters, 10)
sums = map(lambda t: t[0] + t[1], tuples)
print("\nPart E")
print(reduce(lambda x, y: x+y, sums))
