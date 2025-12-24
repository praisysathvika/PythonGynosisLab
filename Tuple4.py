def modify_tuple_list():
    t = ([1, 2], 3, [4, 5])
    t[0].append(3)  # modify first list
    t[2][1] = 99   # modify second list
    return t

modified_tuple = modify_tuple_list()
print(modified_tuple)