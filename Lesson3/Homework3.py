# # ### List Tasks
# #
# # 1. **Count Occurrences**: Given a list and an element, find how many times the element appears in the list.
# my_list = input()
# element = input()
# print(my_list.count(element))

# # 2. **Sum of Elements**: Given a list of numbers, calculate the total of all the elements.
# lst = [1, 2, 2, 3]
# print(sum(lst))

# # 3. **Max Element**: From a given list, determine the largest element.
# lst = [1, 2, 2, 3]
# print(max(lst))

# # 4. **Min Element**: From a given list, determine the smallest element.
# lst = [1, 2, 2, 3]
# print(min(lst))

# # 5. **Check Element**: Given a list and an element, check if the element is present in the list.
# lst = [1, 2, 2, 3]
# element = input()
# print(element in lst)

# # 6. **First Element**: Access the first element of a list, considering what to return if the list is empty.
# lst = [1, 2, 2, 3]
# print(lst[0] if lst else None)
#
# # 7. **Last Element**: Access the last element of a list, considering what to return if the list is empty.
# lst = [1, 2, 2, 3]
# print(lst[-1] if lst else None)
#
# # 8. **Slice List**: Create a new list that contains only the first three elements of the original list.
# lst = [1, 2, 2, 3]
# print(lst[:3])
#
# # 9. **Reverse List**: Create a new list that contains the elements of the original list in reverse order.
# lst = [1, 2, 2, 3]
# print(lst[::-1])
#
# # 10. **Sort List**: Create a new list that contains the elements of the original list in sorted order.
# lst = [1, 2, 2, 3]
# print(sorted(lst))

# # 11. **Remove Duplicates**: Given a list, create a new list that contains only unique elements from the original list.
# lst = [1, 2, 2, 3]
# print(list(set(lst)))
#
# # 12. **Insert Element**: Given a list and an element, insert the element at a specified index.
# lst = [1, 2, 3, 4]
# enter_index = int(input("Enter a index number: "))
# enter_value = int(input("Enter a value: "))
# lst.insert(enter_index, enter_value)
# print(lst)

# # 13. **Index of Element**: Given a list and an element, find the index of the first occurrence of the element.
# lst = [13, 2, 3, 4]
# print(lst.index(2))


# # 14. **Check for Empty List**: Determine if a list is empty and return a boolean.
# lst = [1, 2, 3, 4]
# print(len(lst) == 0)

# # 15. **Count Even Numbers**: Given a list of integers, count how many of them are even.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(len([x for x in lst if x % 2 == 0]))
#
# # 16. **Count Odd Numbers**: Given a list of integers, count how many of them are odd.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(len([x for x in lst if x % 2 != 0]))

# # 17. **Concatenate Lists**: Given two lists, create a new list that combines both lists.
# print([1, 2] + [3, 4])

# # 18. **Find Sublist**: Given a list and a sublist, check if the sublist exists within the list.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in range(len(lst)-1):
#     if lst[i]+1 == lst[i+1]:
#         print(True)
#         break

# # 19. **Replace Element**: Given a list, replace the first occurrence of a specified element with another element.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# element = int(input("element: "))
# new_element = int(input("new element: "))
# lst[lst.index(element)] = new_element
# print(lst)

# # 20. **Find Second Largest**: From a given list, find the second largest element.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(sorted(set(lst))[-2])

# # 21. **Find Second Smallest**: From a given list, find the second smallest element.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(sorted(set(lst))[1])

# # 22. **Filter Even Numbers**: Given a list of integers, create a new list that contains only the even numbers.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_numbers = [x for x in lst if x % 2 == 0]
# print(even_numbers)
#
# # 23. **Filter Odd Numbers**: Given a list of integers, create a new list that contains only the odd numbers.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# odd_numbers = [x for x in lst if x % 2 != 0]
# print(odd_numbers)

# # 24. **List Length**: Determine the number of elements in the list.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(len(lst))

# # 25. **Create a Copy**: Create a new list that is a copy of the original list.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# new_lst = lst.copy()
# print(new_lst)

# # 26. **Get Middle Element**: Given a list, find the middle element. If the list has an even number of elements, return the two middle elements.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print((lst[len(lst)//2-1], lst[len(lst)//2]) if len(lst) % 2 == 0 else lst[len(lst)//2-1])

# # 27. **Find Maximum of Sublist**: Given a list, find the maximum element of a specified sublist.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# start = int(input())
# end = int(input())
# sublist = lst[start:end]
# max_value = max(sublist)
# print(max_value)


# # 28. **Find Minimum of Sublist**: Given a list, find the minimum element of a specified sublist.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# start = int(input())
# end = int(input())
# sublist = lst[start:end]
# max_value = min(sublist)
# print(max_value)

# # 29. **Remove Element by Index**: Given a list and an index, remove the element at that index if it exists.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# given = int(input("Enter a number: "))
# lst.pop(given) if 0 <= given < len(lst) else None
# print(lst)

# # 30. **Check if List is Sorted**: Determine if the list is sorted in ascending order and return a boolean.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(lst == sorted(lst))
#
# # 31. **Repeat Elements**: Given a list and a number, create a new list where each element is repeated that number of times.
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# repeat = int(input("enter the number of times you want to repeat: "))
# result = [x for x in lst for _ in range(repeat)]
# print(result)

# # 32. **Merge and Sort**: Given two lists, create a new sorted list that merges both lists.
# lst = [1, 2,6,8,3,5,7,9,4,6]
# sorted_lst = sorted(lst)
# print(lst+sorted_lst)

# # 33. **Find All Indices**: Given a list and an element, find all the indices of that element in the list.
# lst = [1, 2, 3, 2, 4, 2]
# element = int(input("Enter a number: "))
# print([i for i, x in enumerate(lst) if x == element])

# # 34. **Rotate List**: Given a list, create a new list that is a rotated version of the original list (shift elements to the right).
# lst = [1,2,3,4,5,6,7,8,9]
# given = int(input("Enter a number: "))
# rotate_lst = lst[-given:] + lst[:-given]
# print(rotate_lst)

# # 35. **Create Range List**: Create a list of numbers in a specified range (e.g., from 1 to 10).
# start = 1
# end = 10
# range_list = list(range(start, end+1))
# print(range_list)

# # 36. **Sum of Positive Numbers**: Given a list of numbers, calculate the sum of all positive numbers.
# numbers = [-5, 3, 7, -2, 4, -1]
# positive_sum = 0
# for number in numbers:
#     if number > 0:
#         positive_sum += number
# print(positive_sum)

# # 37. **Sum of Negative Numbers**: Given a list of numbers, calculate the sum of all negative numbers.
# numbers = [-5, 3, 7, -2, 4, -1]
# negative_sum = 0
# for number in numbers:
#     if number < 0:
#         negative_sum += number
# print(negative_sum)

# # 38. **Check Palindrome**: Given a list, check if the list is a palindrome (reads the same forwards and backwards).
# lst = [1, 2, 3, 2, 1]
# if lst == lst[::-1]:
#     print(True)
# else:
#     print(False)


# # 39. **Create Nested List**: Create a new list that contains sublists, where each sublist contains a specified number of elements from the original list.
# lst = [1, 2, 3, 4, 5, 6, 7, 8]
# size = 3
#
# for i in range(0, len(lst), size):
#     print(list(lst[i:i+size]))


# # 40. **Get Unique Elements in Order**: Given a list, create a new list that contains unique elements while maintaining the original order.
#
# lst = [1, 2, 2, 3, 1, 4, 3]
# new_lst =[]
# for i in lst:
#     if i not in new_lst:
#         new_lst.append(i)
# print(new_lst)



# # ### Tuple Tasks
# #
# # # 1. **Count Occurrences**: Given a tuple and an element, find how many times the element appears in the tuple.
# # t = (1, 2, 3, 2, 2)
# # element = 2
# # print(t.count(element))
#
# # 2. **Max Element**: From a given tuple, determine the largest element.
# t = (1, 2, 3, 2, 2)
# print(max(t))
#
# # 3. **Min Element**: From a given tuple, determine the smallest element.
# t = (1, 2, 3, 2, 2)
# print(min(t))
#
# # 4. **Check Element**: Given a tuple and an element, check if the element is present in the tuple.
# t = (1, 2, 3, 2, 2)
# element = 2
# print(element in t)
#
# # 5. **First Element**: Access the first element of a tuple, considering what to return if the tuple is empty.
# t = (1, 2, 3, 2, 2)
# print(t[0] if t else None)
#
# # 6. **Last Element**: Access the last element of a tuple, considering what to return if the tuple is empty.
# t = (1, 2, 3, 2, 2)
# print(t[-1] if t else None)
#
# # 7. **Tuple Length**: Determine the number of elements in the tuple.
# t = (1, 2, 3, 2, 2)
# print(len(t))
#
# # 8. **Slice Tuple**: Create a new tuple that contains only the first three elements of the original tuple.
# t = (1, 2, 3, 2, 2)
# print(t[:3])
#
# # 9. **Concatenate Tuples**: Given two tuples, create a new tuple that combines both.
# t1 = (1, 2)
# t2 = (3, 4)
# print(t1 + t2)
#
# # 10. **Check if Tuple is Empty**: Determine if a tuple has any elements.
# t1 = ()
# print(len(t1) == 0)
#
# # 11. **Get All Indices of Element**: Given a tuple and an element, find all the indices of that element in the tuple.
# t = (1, 2, 3, 2, 4, 2)
# element = 2
# print([i for i in range(len(t))if element == t[i]])


# # 12. **Find Second Largest**: From a given tuple, find the second largest element.
# t = (1, 5, 3, 9, 7)
# print(sorted(t)[-2])
#
# # 13. **Find Second Smallest**: From a given tuple, find the second smallest element.
# t = (1, 5, 3, 9, 7)
# print(sorted(t)[1])

# # 14. **Create a Single Element Tuple**: Create a tuple that contains a single specified element.
# t = (5,)
# print(t)
#
# # 15. **Convert List to Tuple**: Given a list, create a tuple containing the same elements.
# lst = [1, 2, 3]
# t = tuple(lst)
# print(t)
#
# # 16. **Check if Tuple is Sorted**: Determine if the tuple is sorted in ascending order and return a boolean.
# t = (1, 2, 3, 4)
# print(t == tuple(sorted(t)))

# # 17. **Find Maximum of Subtuple**: Given a tuple, find the maximum element of a specified subtuple.
# t = (1, 5, 3, 9, 7)
# print(max(t[1:4]))
#
# # 18. **Find Minimum of Subtuple**: Given a tuple, find the minimum element of a specified subtuple.
# t = (1, 5, 3, 9, 7)
# print(min(t[1:4]))

# # 19. **Remove Element by Value**: Given a tuple and an element, create a new tuple that removes the first occurrence of that element.
# t = (1, 2, 3, 2, 4)
# element = 2
# list(t).remove(element)
# print(tuple(t))

# # 20. **Create Nested Tuple**: Create a new tuple that contains subtuples, where each subtuple contains specified elements from the original tuple.
# t = (1, 2, 3, 2, 4)
# ass = 2
# nested = tuple(t[i:i+ass] for i in range(0, len(t), ass))
# print(nested)

# # 21. **Repeat Elements**: Given a tuple and a number, create a new tuple where each element is repeated that number of times.
# t = (1, 2, 3)
# n = 3
# result = tuple(x for x in t for i in range(n))
# print(result)
#
# # 22. **Create Range Tuple**: Create a tuple of numbers in a specified range (e.g., from 1 to 10).
# range_tuple = tuple(range(1, 11))
# print(range_tuple)
#
#
# # 23. **Reverse Tuple**: Create a new tuple that contains the elements of the original tuple in reverse order.
# t = (1, 2, 3, 4, 5)
# reversed_tuple = t[::-1]
# print(reversed_tuple)
#
# # 24. **Check Palindrome**: Given a tuple, check if the tuple is a palindrome (reads the same forwards and backwards).
# t = (1, 2, 3, 2, 1)
#
# if t == t[::-1]:
#     print(True)
# else:
#     print(False)
#
# # 25. **Get Unique Elements**: Given a tuple, create a new tuple that contains only the unique elements while maintaining the original order.
# t = (1, 2, 2, 3, 1, 4)
# unique = []
#
# for item in t:
#     if item not in unique:
#         unique.append(item)
#
# unique_tuple = tuple(unique)
# print(unique_tuple)




# ### Set Tasks
#
# # 1. **Union of Sets**: Given two sets, create a new set that contains all unique elements from both sets.
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a|b)

# 2. **Intersection of Sets**: Given two sets, create a new set that contains elements common to both sets.
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a&b)

# 3. **Difference of Sets**: Given two sets, create a new set with elements from the first set that are not in the second.
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a-b)

# # 4. **Check Subset**: Given two sets, check if one set is a subset of the other.
# x = {1, 2}
# y = {1, 2, 3}
# print(x.issubset(y))
#
# # 5. **Check Element**: Given a set and an element, check if the element exists in the set.
# s = {1, 2, 3}
# print(2 in s)
# # 6. **Set Length**: Determine the number of unique elements in a set.
# print(len(s))
# # 7. **Convert List to Set**: Given a list, create a new set that contains only the unique elements from that list.
# lst = [1, 2, 2, 3]
# print(set(lst))
#
# # 8. **Remove Element**: Given a set and an element, remove the element if it exists.
# s = {1, 2, 3}
# s.discard(2)
# print(s)
# # 9. **Clear Set**: Create a new empty set from an existing set.
# s = {1, 2}
# s.clear()
# print(s)
#
# # 10. **Check if Set is Empty**: Determine if a set has any elements.
# print(len(s) == 0)
# # 11. **Symmetric Difference**: Given two sets, create a new set that contains elements that are in either set but not in both.
# a = {1, 2, 3}
# b = {3, 4}
# print(a ^ b)
# # 12. **Add Element**: Given a set and an element, add the element to the set if it is not already present.
# s = {1, 2}
# s.add(3)
# print(s)
# # 13. **Pop Element**: Given a set, remove and return an arbitrary element from the set.
# s = {1, 2, 3}
# x = s.pop()
# print(x, s)
# # 14. **Find Maximum**: From a given set of numbers, find the maximum element.
# s = {5, 2, 9}
# print(max(s))
# # 15. **Find Minimum**: From a given set of numbers, find the minimum element.
# print(min(s))
# # 16. **Filter Even Numbers**: Given a set of integers, create a new set that contains only the even numbers.
# s = {1, 2, 3, 4, 5}
# print({x for x in s if x % 2 == 0})
# # 17. **Filter Odd Numbers**: Given a set of integers, create a new set that contains only the odd numbers.
# print({x for x in s if x % 2 != 0})
# # 18. **Create a Set of a Range**: Create a set of numbers in a specified range (e.g., from 1 to 10).
# print(set(range(1, 11)))
# # 19. **Merge and Deduplicate**: Given two lists, create a new set that merges both lists and removes duplicates.
# a = [1, 2, 3]
# b = [3, 4, 5]
# print(set(a + b))
# # 20. **Check Disjoint Sets**: Given two sets, check if they have no elements in common.
# a = {1, 2}
# b = {3, 4}
# print(a.isdisjoint(b))
# # 21. **Remove Duplicates from a List**: Given a list, create a set from it to remove duplicates, then convert back to a list.
# lst = [1, 1, 2, 3]
# print(list(set(lst)))
# # 22. **Count Unique Elements**: Given a list, determine the count of unique elements using a set.
# print(len(set(lst)))
# # 23. **Generate Random Set**: Create a set with a specified number of random integers within a certain range.
# import random
# s = set(random.randint(1, 10) for _ in range(5))
# print(s)
# #
# ### Dictionary Tasks
#
# # 1. **Get Value**: Given a dictionary and a key, retrieve the associated value, considering what to return if the key doesn’t exist.
# my_dict = {"a": 1, "b": 2}
# key = "c"
#
# print(my_dict.get(key, "not found"))


# # 2. **Check Key**: Given a dictionary and a key, check if the key is present in the dictionary.
# my_dict = {"a": 1, "b": 2}
# key = "a"
# print(key in my_dict)

# # 3. **Count Keys**: Determine the number of keys in the dictionary.
# my_dict = {"a": 1, "b": 2}
# print(len(my_dict))
#
# # 4. **Get All Keys**: Create a list that contains all the keys in the dictionary.
# my_dict = {"a": 1, "b": 2}
# print(list(my_dict.keys()))

# # 5. **Get All Values**: Create a list that contains all the values in the dictionary.
# my_dict = {"a": 1, "b": 2}
# print(list(my_dict.values()))

# # 6. **Merge Dictionaries**: Given two dictionaries, create a new dictionary that combines both.
# d1 = {"a": 1}
# d2 = {"b": 2}
# print(d1 | d2)

# # 7. **Remove Key**: Given a dictionary and a key, remove the key if it exists, handling the case if it doesn’t.
# my_dict = {"a": 1, "b": 2}
# print(my_dict.pop("c","not found"))

# # 8. **Clear Dictionary**: Create a new empty dictionary.
# my_dict = {}
# print(my_dict)

# # 9. **Check if Dictionary is Empty**: Determine if a dictionary has any elements.
# my_dict = {}
# print(len(my_dict) == 0)

# # 10. **Get Key-Value Pair**: Given a dictionary and a key, retrieve the key-value pair if the key exists.
# my_dict = {"a": 1, "b": 2}
# key = "b"
# print(key, my_dict[key])

# # 11. **Update Value**: Given a dictionary, update the value for a specified key.
# my_dict = {"a": 1, "b": 2}
# key = "b"
# value = 45
# my_dict[key] = value
# print(my_dict)
#
# # 12. **Count Value Occurrences**: Given a dictionary, count how many times a specific value appears across the keys.
# my_dict = {"a": 2, "b": 1, "c": 2}
# value = 2
# print(list(my_dict.values()).count(value))

# # 13. **Invert Dictionary**: Given a dictionary, create a new dictionary that swaps keys and values.
# my_dict = {"a": 1, "b": 2, "c": 3}
# new_dict = {y: x for x, y in my_dict.items()}
# print(new_dict)

# # 14. **Find Keys with Value**: Given a dictionary and a value, create a list of all keys that have that value.
# my_dict = {"a": 1, "b": 2, "c": 2}
# value = 2
# print([x for x,y in my_dict.items() if y==value])

# # 15. **Create a Dictionary from Lists**: Given two lists (one of keys and one of values), create a dictionary that pairs them.
# keys = ["a", "b", "c"]
# values = [1, 2, 3]
#
# dicttt = dict(zip(keys, values))
# print(dicttt)

# # 16. **Check for Nested Dictionaries**: Given a dictionary, check if any values are also dictionaries.
# my_dict = {"a": 1, "b": {"x": 10}}
# # has_nested = any(isinstance(x, dict) for x in my_dict.values())
# has_nested = any(type(x) == dict for x in my_dict.values())
# print(has_nested)

# # 17. **Get Nested Value**: Given a nested dictionary, retrieve a value from within one of the inner dictionaries.
# my_dict = {"a": {"x": 10, "y": 20}}
# print(my_dict["a"]["y"])
#
# # 18. **Create Default Dictionary**: Create a dictionary that provides a default value for missing keys.
# my_dict = {}
# print(my_dict.get("age", 18))

# # 19. **Count Unique Values**: Given a dictionary, determine the number of unique values it contains.
# my_dict = {"a": 1, "b": 2, "c": 1}
# print(len(set(my_dict.values())))

# # 20. **Sort Dictionary by Key**: Create a new dictionary sorted by keys.
# my_dict = {"b": 2, "a": 1, "c": 3}
# print(sorted(my_dict.items()))

# # 21. **Sort Dictionary by Value**: Create a new dictionary sorted by values.
# my_dict = {"a": 3, "b": 1, "c": 2}
# sorted_dict = dict(sorted(my_dict.items(), key=lambda x: x[1]))
# print(sorted_dict)
#
# # 22. **Filter by Value**: Given a dictionary, create a new dictionary that only includes items with values that meet a certain condition.
# my_dict = {"a": 1, "b": 3, "c": 2}
# filtered = {k: v for k, v in my_dict.items() if v > 2}
# print(filtered)
#
# # 23. **Check for Common Keys**: Given two dictionaries, check if they have any keys in common.
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
#
# common = set(d1) & set(d2)
# print(bool(common))
#
#
# # 24. **Create Dictionary from Tuple**: Given a tuple of key-value pairs, create a dictionary from it.
# pairs = (("a", 1), ("b", 2))
# result = dict(pairs)
# print(result)
#
#
# # 25. **Get the First Key-Value Pair**: Retrieve the first key-value pair from a dictionary.
# my_dict = {"a": 1, "b": 2}
# first_item = next(iter(my_dict.items()))
# print(first_item)

