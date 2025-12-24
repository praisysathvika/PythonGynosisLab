def second_largest(lst):
       largest, second = float('-inf'), float('-inf')
       for num in lst:
           if num > largest:
               second = largest
               largest = num
           elif num > second and num != largest:
               second = num
       return second

   
print(second_largest([10, 20, 4, 45, 99])) 