import copy

print("=== 1. CREATION & BASIC PROPERTIES ===")
empty_list = []
numbers = [10, 20, 30, 40, 50]
mixed = [1, "Python", 3.14, True]          # Heterogeneous elements
from_string = list("CODE")                 # Using list() constructor

print("Numbers:", numbers)
print("Mixed:", mixed)
print("From string:", from_string)
print("Length of numbers:", len(numbers))


print("\n=== 2. INDEXING & SLICING ===")
# Zero-based positive indexing & negative indexing
print("First element (index 0):", numbers[0])
print("Last element (index -1):", numbers[-1])

# Slicing syntax: [start : stop : step]
print("Slice [1:4]:", numbers[1:4])        # Elements at index 1, 2, 3
print("Every 2nd item [::2]:", numbers[::2])
print("Reversed via slice [::-1]:", numbers[::-1])


print("\n=== 3. ADDING & MODIFYING ELEMENTS ===")
fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"                    # Update in place
fruits.append("date")                      # Add single item to end
fruits.insert(1, "apricot")                # Insert at specific index
fruits.extend(["elderberry", "fig"])       # Merge another iterable
print("Modified fruits:", fruits)


print("\n=== 4. REMOVING ELEMENTS ===")
removed_by_value = fruits.remove("cherry") # Removes first matching value (returns None)
popped_last = fruits.pop()                 # Removes and returns last item
popped_index = fruits.pop(1)               # Removes and returns item at index 1
del fruits[0]                              # Delete by index/slice
print("remover by value",removed_by_value)
print("Popped last:", popped_last)
print("Popped index 1:", popped_index)
print("Remaining fruits:", fruits)


print("\n=== 5. SEARCHING, COUNTING & ORDERING ===")
scores = [88, 92, 75, 92, 60, 100]
print("Count of 92:", scores.count(92))
print("First index of 92:", scores.index(92))
print("Is 75 in scores?:", 75 in scores)
print("Max / Min / Sum:", max(scores), min(scores), sum(scores))

# sorted() returns a NEW list; .sort() mutates IN PLACE
asc_copy = sorted(scores)
scores.sort(reverse=True)
scores.reverse()                           # Reverses current order in place
print("Sorted copy:", asc_copy)
print("Mutated scores:", scores)


print("\n=== 6. MEMORY & COPYING TRAP (ALIAS vs SHALLOW vs DEEP) ===")
original = [[1, 2], [3, 4]]
alias = original                           # Points to SAME object in memory
shallow = original.copy()                  # New outer list, shared inner lists
deep = copy.deepcopy(original)             # Completely independent copy

shallow[0][0] = 999                        # Modifies inner list in BOTH original & shallow
print("Original after shallow edit:", original)
print("Deep copy remains untouched:", deep)


print("\n=== 7. NESTED LISTS (2D MATRIX) ===")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Row 1, Col 2 value:", matrix[1][2]) # 6


print("\n=== 8. LIST COMPREHENSIONS ===")
# Syntax: [expression for item in iterable if condition]
raw = [1, 2, 3, 4, 5, 6, 7, 8]
even_squares = [x ** 2 for x in raw if x % 2 == 0]
labels = ["Even" if x % 2 == 0 else "Odd" for x in raw[:4]]

print("Even squares:", even_squares)
print("Labels:", labels)
