def sum_nested_lists(nested):
       return [sum(inner) for inner in nested]

   
nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(sum_nested_lists(nested))