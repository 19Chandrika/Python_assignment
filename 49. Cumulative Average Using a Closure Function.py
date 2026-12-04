# 49. Cumulative Average Using a Closure Function
def cumulative_average():
    numbers = []

    def calculate(num):
        numbers.append(num)
        avg = sum(numbers) / len(numbers)
        print(avg)

    return calculate
n = int(input())
avg_function = cumulative_average()
for i in range(n):
    num = int(input())
    avg_function(num)