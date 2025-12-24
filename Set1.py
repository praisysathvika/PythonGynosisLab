def set_operations(set1, set2):
    union = set1 | set2
    intersection = set1 & set2
    difference = set1 - set2
    symmetric_diff = set1 ^ set2
    return union, intersection, difference, symmetric_diff
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
union, inter, diff, sym_diff = set_operations(set1, set2)
print(f"Union: {union}\nIntersection: {inter}\nDifference: {diff}\nSymmetric Diff: {sym_diff}")