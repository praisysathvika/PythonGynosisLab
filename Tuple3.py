def count_element(t, elem):
       count = 0
       for item in t:
           if item == elem:
               count += 1
       return count

my_tuple = (1, 2, 2, 3, 2, 4)
element = 2
print(f"Occurrences of {element}: {count_element(my_tuple, element)}")