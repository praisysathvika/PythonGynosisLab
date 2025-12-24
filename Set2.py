def remove_common(set1, set2):
    return set1 - set2, set2 - set1

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
result1, result2 = remove_common(set1, set2)
print(f"Set1 without common: {result1}\nSet2 without common: {result2}")