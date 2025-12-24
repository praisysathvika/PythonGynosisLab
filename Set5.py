def unique_list(input_list):
    return list(set(input_list))

lst = [1, 2, 2, 3, 4, 4, 5]
unique_lst = unique_list(lst)
print(f"Unique list: {unique_lst}")