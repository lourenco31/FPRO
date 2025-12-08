# List Basics in Python

## 1. Creating Lists
print("--- 1. Creating Lists ---")

# Standard creation using square brackets
standard_list = [10, 20, 30, 40, 50, 20]
print(f"Standard List: {standard_list}")

# List from a tuple or other iterable
list_from_tuple = list((5, 15, 25))
print(f"List from Tuple: {list_from_tuple}")

# List containing mixed types
mixed_list = [1, "two", 3.0, True]
print(f"Mixed List: {mixed_list}")

## 2. Accessing Elements (Indexing and Slicing)
print("--- 2. Accessing Elements ---")

# Indexing (accessing by position)
first_element = standard_list[0]
last_element = standard_list[-1]
print(f"First element (Index 0): {first_element}")
print(f"Last element (Index -1): {last_element}")

# Slicing (getting a subset)
subset = standard_list[1:4]  # Elements from index 1 up to (but not including) 4
print(f"Slice (Index 1 to 3): {subset}")

# Reverse slicing
reversed_list_copy = standard_list[::-1]
print(f"Reversed List Copy: {reversed_list_copy}")

## 3. Basic Operations
print("--- 3. Basic Operations ---")

list_a = [1, 2]
list_b = ['a', 'b']

# Concatenation (+)
combined_list = list_a + list_b
print(f"Concatenation (list_a + list_b): {combined_list}")

# Repetition (*)
repeated_list = list_a * 3
print(f"Repetition (list_a * 3): {repeated_list}")

# Membership (in / not in)
is_present = 30 in standard_list
is_absent = 99 not in standard_list
print(f"Is 30 in standard_list? {is_present}")
print(f"Is 99 absent from standard_list? {is_absent}")

## 4. List Mutability and Modification Methods
print("--- 4. List Mutability and Modification Methods ---")

generic_list = [1, 2, 3]
print(f"Original List: {generic_list}")

# Direct assignment (mutability - changing an element in place)
generic_list[1] = 99
print(f"After generic_list[1] = 99: {generic_list}")

# append(element) - Adds an element to the end of the list
generic_list.append(40)
print(f"After .append(40): {generic_list}")

# insert(index, element) - Inserts an element at a specific position
generic_list.insert(0, 5) # Inserts 5 at index 0
print(f"After .insert(0, 5): {generic_list}")

# extend(iterable) - Appends elements from an iterable
generic_list.extend([10, 20])
print(f"After .extend([10, 20]): {generic_list}")

# pop(index) - Removes and returns the item at a given position (defaults to the last item)
popped_item = generic_list.pop() # Removes 20 (the last item)
print(f"After .pop() (removed item: {popped_item}): {generic_list}")
popped_item = generic_list.pop(4) # Removes item at index 4
print(f"After .pop(4) (removed item: {popped_item}): {generic_list}")

# remove(value) - Removes the first occurrence of a value
generic_list.remove(99)
print(f"After .remove(99): {generic_list}")

# del statement - Deletes item(s) by index or slice
del generic_list[0] # Deletes the element at index 0 (which is 0)
print(f"After del generic_list[0]: {generic_list}")

# clear() - Removes all items from the list
generic_list.clear()
print(f"After .clear(): {generic_list}")

## 5. List Rearrangement and Utility Methods
print("--- 5. List Rearrangement and Utility Methods ---")

sort_list = [5, 1, 8, 2, 8]
print(f"List before sort/reverse: {sort_list}")

# sort() - Sorts the list IN PLACE (modifies the original list)
sort_list.sort()
print(f"After .sort(): {sort_list}")

# reverse() - Reverses the list IN PLACE (modifies the original list)
sort_list.reverse()
print(f"After .reverse(): {sort_list}")

# count() - counts occurrences of a value
count_of_8 = sort_list.count(8)
print(f"Count of 8 in sort_list: {count_of_8}")

# index() - finds the index of the first occurence of a value
index_of_2 = sort_list.index(2)
print(f"First index of 2: {index_of_2}")

## 6. Unpacking and Built-in Functions
print("--- 6. Unpacking and Built-in Functions ---")

# Unpacking works the same way for lists
coords = [100, 200]
x, y = coords
print(f"Unpacked variables: x={x}, y={y}")

# Built-in sorted() - returns a new sorted list (does not modify the original)
unsorted_list = [9, 3, 6]
print(f"Original list before sorted(): {unsorted_list}")
new_sorted_list = sorted(unsorted_list)
print(f"Original list after sorted(): {unsorted_list}")
print(f"New sorted list: {new_sorted_list}")

# Other built-in functions
print(f"Length of unsorted_list: {len(unsorted_list)}")
print(f"Min value: {min(unsorted_list)}, Max value: {max(unsorted_list)}")

## 7. Deleting a list with del
print("--- 7. Deleting a List ---")
temp_list = [1, 2, 3]
print(f"Temporary List before deletion: {temp_list}")
del temp_list
try:
    print(temp_list)
except NameError as e:
    print(f"Caught a NameError after deletion: {e}")