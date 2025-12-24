def list_of_tuples_to_dict(lst):
       return dict(lst)

tuple_list = [('a', 1), ('b', 2), ('c', 3)]
result_dict = list_of_tuples_to_dict(tuple_list)
print(result_dict)