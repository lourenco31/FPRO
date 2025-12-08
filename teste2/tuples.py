# Tuple Basics in Python

## 1. Creating Tuples
print("--- 1. Creating Tuples ---")

# Standard creation using parentheses
standard_tuple = (10, 20, 30, 40, 50, 20)
print(f"Standard Tuple: {standard_tuple}")

# Single element tuple (requires a trailing comma)
single_element_tuple = ("Hello",)
print(f"Single Element Tuple: {single_element_tuple}")

## 2. Accessing Elements (Indexing and Slicing)
print("--- 2. Accessing Elements ---")

# Indexing (accessing by position)
first_element = standard_tuple[0]
last_element = standard_tuple[-1]
print(f"First element (Index 0): {first_element}")
print(f"Last element (Index -1): {last_element}")

# Slicing (getting a subset)
subset = standard_tuple[1:4]  # Elements from index 1 up to (but not including) 4
print(f"Slice (Index 1 to 3): {subset}")

# Reverse slicing
reversed_tuple = standard_tuple[::-1]
print(f"Reversed Tuple: {reversed_tuple}")

## 3. Basic Operations
print("--- 3. Basic Operations ---")

tuple_a = (1, 2)
tuple_b = ('a', 'b')

# Concatenation (+)
combined_tuple = tuple_a + tuple_b
print(f"Concatenation (tuple_a + tuple_b): {combined_tuple}")

# Repetition (*)
repeated_tuple = tuple_a * 3
print(f"Repetition (tuple_a * 3): {repeated_tuple}")

# Membership (in / not in)
is_present = 30 in standard_tuple
is_absent = 99 not in standard_tuple
print(f"Is 30 in standard_tuple? {is_present}")
print(f"Is 99 absent from standard_tuple? {is_absent}")


## 4. Tuple Methods
print("--- 4. Tuple Methods ---")

# count() - counts occurrences of a value
count_of_20 = standard_tuple.count(20)
print(f"Count of 20 in standard_tuple: {count_of_20}")

# index() - finds the index of the first occurence of a value
index_of_40 = standard_tuple.index(40)
print(f"First index of 40: {index_of_40}")

# Note: standard_tuple.index(99) would raise a ValueError because 99 is not in the tuple

## 5. Unpacking
print("--- 5. Unpacking ---")

# Unpacking (assigning tuple elements to separate variables)
fruit_tuple = ('Apple', 'Banana', 'Cherry')
f1, f2, f3 = fruit_tuple
print(f"Unpacked variables: f1={f1}, f2={f2}, f3={f3}")

## 6. Other Built-in Functions
print("--- 6. Other Built-in Functions ---")

numeric_tuple = (10, 5, 25, 1)

# len() - length of the tuple
length = len(numeric_tuple)
print(f"Length of numeric_tuple: {length}")

# min() / max() - smallest/largest element
smallest = min(numeric_tuple)
largest = max(numeric_tuple)
print(f"Minimum value: {smallest}, Maximum value: {largest}")

# sorted() - returns a new LIST with sorted elements
sorted_list = sorted(numeric_tuple)
print(f"Sorted elements (returned as a list): {sorted_list}")

# tuple() - converting another iterable (like a list) to a tuple
my_list = [100, 200, 300]
new_tuple = tuple(my_list)
print(f"List converted to Tuple: {new_tuple}")

## 7. Immutability Demonstration (Attempted Modification)
print("--- 7. Immutability Demonstration ---")
try:
    # This will cause a TypeError because tuples are immutable
    standard_tuple[0] = 99
except TypeError as e:
    print(f"Caught a TypeError: {e}")

## 8. Deleting a tuple with del
print("--- 8. Deleting a Tuple ---")
temp_tuple = (1, 2, 3)
print(f"Temporary Tuple before deletion: {temp_tuple}")
del temp_tuple
try:
    print(temp_tuple)
except NameError as e:
    print(f"Caught a NameError after deletion: {e}")