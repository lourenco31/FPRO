# Dictionary Basics in Python

## 1. Creating Dictionaries
print("--- 1. Creating Dictionaries ---")

# Standard creation using curly braces {key: value}
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(f"Standard Dict: {person}")

# Using the dict() constructor
# Note: keys in the constructor are not strings (name=...)
car = dict(brand="Toyota", model="Corolla", year=2020)
print(f"Dict from constructor: {car}")

# Empty dictionary
empty_dict = {}
print(f"Empty Dict: {empty_dict}")

## 2. Accessing Elements
print("--- 2. Accessing Elements ---")

# Accessing by Key
# If the key doesn't exist, this raises a KeyError
print(f"Name: {person['name']}")

# Trying to access a non-existent key (uncomment to see the error)
try:
    print(person["salary"])
except KeyError as e:
    print(f"KeyError after person[\"salary\"]: {e}")

# Accessing using .get() (Safe method)
# Returns None (or a default value) if key doesn't exist, instead of crashing
print(f"Age using .get(): {person.get('age')}")
print(f"Non-existent key using .get(): {person.get('salary', 'Not Specified')}")

# Accessing Keys, Values, and Items
print(f"All Keys: {list(person.keys())}")
print(f"All Values: {list(person.values())}")
print(f"All Items (pairs): {list(person.items())}")

## 3. Modifying Dictionaries
print("--- 3. Modifying Dictionaries ---")

# Adding a new key-value pair
person["job"] = "Engineer"
print(f"After adding 'job': {person}")

# Updating an existing value
person["age"] = 31
print(f"After updating 'age': {person}")

## 4. Removing Elements
print("--- 4. Removing Elements ---")

# pop(key) - Removes item by key and returns its value
removed_job = person.pop("job")
print(f"After .pop('job') (removed value: {removed_job}): {person}")

# popitem() - Removes and returns the last inserted item (LIFO order in Python 3.7+)
last_item = person.popitem()
print(f"After .popitem() (removed: {last_item}): {person}")

# del statement - Deletes item by key
del person["age"]
print(f"After del person['age']: {person}")

# clear() - Empties the dictionary
person.clear()
print(f"After .clear(): {person}")

## 5. Iteration and Membership
print("--- 5. Iteration and Membership ---")

inventory = {"apples": 10, "bananas": 5, "oranges": 8}

# Checking existence (checks KEYS, not values)
is_key_present = "apples" in inventory
print(f"Is 'apples' a key? {is_key_present}")

# Iterating through keys (default)
print("Keys:", end=" ")
for k in inventory:
    print(k, end=" ")
print()

# Iterating through values
print("Values:", end=" ")
for v in inventory.values():
    print(v, end=" ")
print()

# Iterating through items (key and value)
print("Items:")
for k, v in inventory.items():
    print(f"  - {k}: {v}")
