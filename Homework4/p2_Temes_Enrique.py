from p1_Temes_Enrique import rnd_gen
from itertools import islice, filterfalse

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
for tuple in islice(filt, 8):
    print(tuple)


