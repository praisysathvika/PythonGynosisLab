def tuple_min_max(t):
       return min(t), max(t)

my_tuple = (10, 4, 7, 23, 1)
min_val, max_val = tuple_min_max(my_tuple)
print(f"Min: {min_val}, Max: {max_val}")