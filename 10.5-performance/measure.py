# Measure before you optimize: timeit
import timeit

numbers = list(range(10_000))
number_set = set(numbers)

t_list = timeit.timeit(lambda: 9_999 in numbers, number=1_000)
t_set = timeit.timeit(lambda: 9_999 in number_set, number=1_000)
print(f"Search the list: {t_list:.4f} s")
print(f"Search the set:  {t_set:.4f} s")
