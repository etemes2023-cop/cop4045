a = 22695477
c = 1
m = 2**32
class RndSeq:
    def __init__(self, n, x0):
        self.n = n
        self.x0 = x0
        self.count = 0
        self.seed = self.x0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration
        else:
           x_n = ((a*self.seed) + c) % m
           self.seed = x_n
           self.count += 1
           return x_n 

def rnd_gen(x0, n):
    count = 0
    if n >= 0:
        seed = x0
        for i in range(0, n):
            x_n = ((a*seed) + c) % m
            seed = x_n
            count += 1
            yield x_n
    else:
       seed = x0
       while True:
           x_n = ((a*seed) + c) % m
           seed = x_n
           yield x_n

def main():
    n = int(input("Enter n: "))
    x0 = int(input("Enter x0: "))
    rnd = RndSeq(n, x0)
    if n >= 0:
        for i in rnd:
            print(i)
    else:
        val = int(input("Number of values you want printed: "))
        for i in val:
            print(i)

    n = int(input("Enter n: "))
    x0 = int(input("Enter x0: "))
    rnd = rnd_gen(x0, n)
    if n >= 0:
        for i in rnd:
            print(i)
    else:
        val = int(input("Number of values you want printed: "))
        for i in range(val):
            print(i)

main()