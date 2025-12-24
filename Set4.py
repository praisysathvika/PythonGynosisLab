def print_greater_than(set1, num):
    for elem in set1:
        if elem > num:
            print(elem)


my_set = {10, 20, 5, 30}
threshold = 15
print_greater_than(my_set, threshold)