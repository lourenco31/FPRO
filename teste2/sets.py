# Set Basics in Python

## 1. Creating Sets
print("--- 1. Creating Sets ---")

# Standard creation using curly braces
# Note: Sets have no keys, just values.
number_set = {1, 2, 3, 4, 5}
print(f"Standard Set: {number_set}")

# Creating a set from a list (Removes Duplicates automatically)
raw_data = [10, 20, 20, 30, 10]
unique_set = set(raw_data)
print(f"Set from list (duplicates removed): {unique_set}")

# Important: Creating an empty set
# empty_dict = {}  <-- This creates a DICTIONARY
empty_set = set() # <-- This creates a SET
print(f"Type of empty_set: {type(empty_set)}")

## 2. Accessing Elements
print("--- 2. Accessing Elements ---")

# Sets are UNORDERED and UNINDEXED.
# You cannot do: number_set[0] -> TypeError

# You must iterate or check membership
print("Iterating through set:", end=" ")
for num in number_set:
    print(num, end=" ")
print()

## 3. Modifying Sets
print("--- 3. Modifying Sets ---")

my_set = {1, 2, 3}

# add() - Adds a single element
my_set.add(4)
print(f"After .add(4): {my_set}")

# update() - Adds multiple elements from a list/tuple/set
my_set.update([3, 4, 5, 6]) # 3 and 4 are ignored as they exist
print(f"After .update([3, 4, 5, 6]): {my_set}")

## 4. Removing Elements
print("--- 4. Removing Elements ---")

# remove(value) - Removes element. Raises KeyError if not found.
my_set.remove(6)
print(f"After .remove(6): {my_set}")

# raise KeyError example (uncomment to see the error)
try:
    my_set.remove(99) # 99 is not in set
except KeyError as e:
    print(f"KeyError after .remove(99): {e}")

# discard(value) - Removes element. Does NOTHING if not found (No error).
my_set.discard(99) # 99 is not in set, no error raised
print(f"After .discard(99): {my_set}")

# pop() - Removes and returns a RANDOM element (sets are unordered)
popped_val = my_set.pop()
print(f"After .pop() (removed: {popped_val}, chosen randomly): {my_set}")

# clear() - Empties the set
my_set.clear()
print(f"After .clear(): {my_set}")

## 5. Mathematical Set Operations
print("--- 5. Mathematical Set Operations ---")

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(f"Set A: {set_a}")
print(f"Set B: {set_b}")

# Union (|) - Items in A OR B
union_set = set_a | set_b  # or set_a.union(set_b)
print(f"Union (A | B): {union_set}")

# Intersection (&) - Items in BOTH A AND B
intersection_set = set_a & set_b # or set_a.intersection(set_b)
print(f"Intersection (A & B): {intersection_set}")

# Difference (-) - Items in A but NOT in B
diff_set = set_a - set_b # or set_a.difference(set_b)
print(f"Difference (A - B): {diff_set}")

# Symmetric Difference (^) - Items in A or B, but NOT BOTH
sym_diff_set = set_a ^ set_b # or set_a.symmetric_difference(set_b)
print(f"Symmetric Difference (A ^ B): {sym_diff_set}")

## 6. Set Membership and Subsets
print("--- 6. Set Membership and Subsets ---")

small_set = {1, 2}
big_set = {1, 2, 3, 4, 5}

# Check membership
is_in = 3 in big_set
print(f"Is 3 in big_set? {is_in}")
is_not_in = 6 not in big_set
print(f"Is 6 not in big_set? {is_not_in}")

# Check for subset
is_subset = small_set.issubset(big_set) # or small_set <= big_set
print(f"Is small_set a subset of big_set? {is_subset}")

# Check for superset
is_superset = big_set.issuperset(small_set) # or big_set >= small_set
print(f"Is big_set a superset of small_set? {is_superset}")

# Disjoint (no common elements)
no_overlap = {10, 11}.isdisjoint(big_set)
print(f"Is {10, 11} disjoint from big_set? {no_overlap}")