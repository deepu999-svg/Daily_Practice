import sys
from collections import namedtuple

print("=== 1. CREATION & SINGLE-ELEMENT TRAP ===")
empty_tuple = ()
coordinates = (10, 20, 30)
no_parens = 1, 2, 3                        # Parentheses are optional (tuple packing)
from_list = tuple(["A", "B", "C"])         # Using tuple() constructor

# CRITICAL TRAP: A single item in parentheses without a comma is NOT a tuple
not_a_tuple = (42)
single_tuple = (42,)

print("Coordinates:", coordinates)
print("Type of (42):", type(not_a_tuple))
print("Type of (42,):", type(single_tuple))
print("Length of coordinates:", len(coordinates))


print("\n=== 2. INDEXING, SLICING & CONCATENATION ===")
colors = ("red", "green", "blue", "yellow", "purple")
print("First item (index 0):", colors[0])
print("Last item (index -1):", colors[-1])
print("Slice [1:4]:", colors[1:4])
print("Reversed [::-1]:", colors[::-1])

# Tuples cannot be edited, so combining creates a NEW tuple
extended = colors + ("orange", "pink")
repeated = ("Hi",) * 3
print("Concatenated (new tuple):", extended)
print("Repeated:", repeated)


print("\n=== 3. IMMUTABILITY & THE MUTABLE-ELEMENT EXCEPTION ===")
# Direct modification raises TypeError
try:
    coordinates[0] = 99
except TypeError as e:
    print("Blocked direct edit:", e)

# TRAP: If a tuple holds a mutable object (like a list), that inner list CAN change
hybrid_tuple = (1, 2, ["x", "y"])
hybrid_tuple[2].append("z")
print("Hybrid tuple after inner list edit:", hybrid_tuple)


print("\n=== 4. PACKING & UNPACKING ===")
student = ("Alice", 21, "Computer Science", "A+")

# Standard unpacking (variable count must match tuple length)
name, age, major, grade = student
print(f"Unpacked -> Name: {name}, Major: {major}")

# Extended unpacking using * (star operator)
numbers = (10, 20, 30, 40, 50)
first, *middle, last = numbers
print(f"First: {first}, Middle (as list): {middle}, Last: {last}")

# Variable swapping without a temporary variable
a, b = 5, 10
a, b = b, a
print(f"Swapped -> a: {a}, b: {b}")


print("\n=== 5. BUILT-IN METHODS & AGGREGATION ===")
# Tuples only have 2 methods (.count and .index) because they cannot mutate
grades = (85, 90, 78, 90, 92, 90)
print("Count of 90:", grades.count(90))
print("First index of 90:", grades.index(90))
print("Is 78 in grades?:", 78 in grades)
print("Max / Min / Sum:", max(grades), min(grades), sum(grades))

# sorted() works on tuples, but always returns a LIST
sorted_grades = sorted(grades)
print("Sorted output (returns list):", sorted_grades)


print("\n=== 6. TUPLES AS DICTIONARY KEYS & MEMORY COMPARISON ===")
# Tuples with immutable elements are hashable, so they work as dict keys (lists do not)
locations = {
    (15.7366, 79.2704): "Markapur",
    (17.3850, 78.4867): "Hyderabad"
}
print("Lookup by tuple key:", locations[(15.7366, 79.2704)])

# Memory footprint comparison
sample_list = [1, 2, 3, 4, 5]
sample_tuple = (1, 2, 3, 4, 5)
print(f"Memory -> List: {sys.getsizeof(sample_list)} bytes | Tuple: {sys.getsizeof(sample_tuple)} bytes")


print("\n=== 7. NAMED TUPLES (READABLE RECORDS) ===")
Point = namedtuple("Point", ["x", "y"])
p1 = Point(12, 24)
print(f"NamedTuple -> x: {p1.x}, y: {p1.y} (Also indexable: p1[0] = {p1[0]})")
