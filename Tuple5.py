def swap_tuples(t1, t2):
    t1, t2 = t2, t1
    return t1, t2

tuple1 = (1, 2)
tuple2 = (3, 4)
tuple1, tuple2 = swap_tuples(tuple1, tuple2)
print(f"Tuple1: {tuple1}, Tuple2: {tuple2}")