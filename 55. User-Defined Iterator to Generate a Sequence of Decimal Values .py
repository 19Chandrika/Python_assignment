# 55. Create a User-Defined Iterator to Generate a Sequence of Decimal Values 
class NumberIterator:

    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.start <= self.stop:
            value = self.start
            self.start += self.step
            return round(value, 2)
        else:
            raise StopIteration

numbers = NumberIterator(0.0, 1.0, 0.25)
for num in numbers:
    print(num)