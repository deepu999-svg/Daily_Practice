import time

print("=== 1. CREATION, UNIQUENESS & THE EMPTY-SET TRAP ===")
# Curly braces with elements create a set; duplicates are automatically removed
numbers = {10, 20, 30, 20, 10, 40}
from_list = set(["apple", "banana", "apple", "cherry"])
from_string = set("MISSISSIPPI")          # Extracts unique characters

# CRITICAL TRAP: Empty {} creates a DICT, not a set!
empty_dict = {}
empty_set = set()

print("Unique numbers:", numbers)
print("From list (deduplicated):", from_list)
print("Unique letters in MISSISSIPPI:", from_string)
print("Type of {}:", type(empty_dict))
print("Type of set():", type(empty_set))


print("\n=== 2. UNORDERED NATURE & HASHABILITY RULES ===")
# Sets are unordered: indexing (numbers[0]) raises TypeError
try:
    print(numbers[0])
except TypeError as e:
    print("Blocked indexing:", e)

# Set elements MUST be immutable (hashable). Lists cannot go inside a set.
try:
    invalid_set = {1, 2, [3, 4]}
except TypeError as e:
    print("Blocked mutable item in set:", e)

valid_set = {1, "hello", (3, 4)}          # Tuples are valid inside sets
print("Valid set with tuple:", valid_set)


print("\n=== 3. ADDING & REMOVING ELEMENTS ===")
skills = {"Python", "Git"}
skills.add("SQL")                         # Add single item
skills.update(["FastAPI", "Linux", "Git"])# Add multiple items from iterable
print("After add & update:", skills)

# .remove() raises KeyError if missing; .discard() fails silently
skills.discard("Java")                    # Safe removal (no error)
skills.remove("Git")                      # Raises KeyError if "Git" wasn't there
popped_item = skills.pop()                # Removes & returns an ARBITRARY item

print("Popped arbitrary item:", popped_item)
print("Remaining skills:", skills)


print("\n=== 4. MATHEMATICAL SET OPERATIONS ===")
backend = {"Python", "SQL", "FastAPI", "Docker"}
frontend = {"HTML", "CSS", "React", "Python"}

# 1. Union (all unique items from both) -> | or .union()
print("Union (All skills):", backend | frontend)

# 2. Intersection (common items in both) -> & or .intersection()
print("Intersection (Shared):", backend & frontend)

# 3. Difference (in backend, NOT in frontend) -> - or .difference()
print("Difference (Backend only):", backend - frontend)

# 4. Symmetric Difference (in either, NOT both) -> ^ or .symmetric_difference()
print("Symmetric Diff (Exclusive):", backend ^ frontend)


print("\n=== 5. SUBSET, SUPERSET & DISJOINT CHECKS ===")
team_a = {"Python", "SQL"}
team_b = {"Python", "SQL", "Docker", "Linux"}
team_c = {"Java", "Spring"}

print("Is team_a a subset of team_b?:", team_a.issubset(team_b))       # True (<=)
print("Is team_b a superset of team_a?:", team_b.issuperset(team_a))   # True (>=)
print("Are team_a and team_c completely separate?:", team_a.isdisjoint(team_c)) # True


print("\n=== 6. FROZENSET (IMMUTABLE SET) ===")
# frozenset cannot be modified after creation, making it hashable!
read_only_roles = frozenset(["admin", "editor", "viewer"])
try:
    read_only_roles.add("guest")
except AttributeError as e:
    print("Blocked frozenset edit:", e)

# Because frozenset is hashable, it can be a dict key or nested inside another set
permissions = {read_only_roles: "Full System Access"}
print("Frozenset as dict key:", permissions[read_only_roles])


print("\n=== 7. SET COMPREHENSIONS & O(1) LOOKUP SPEED ===")
# Syntax: {expression for item in iterable if condition}
raw_nums = [1, 2, 2, 3, 4, 4, 5, 6]
unique_even_squares = {x ** 2 for x in raw_nums if x % 2 == 0}
print("Set comprehension result:", unique_even_squares)

# Speed Benchmark: Membership check ('in') in List O(n) vs Set O(1)
big_list = list(range(1_000_000))
big_set = set(big_list)
target = 999_999

start = time.perf_counter()
_ = target in big_list
list_time = (time.perf_counter() - start) * 1000

start = time.perf_counter()
_ = target in big_set
set_time = (time.perf_counter() - start) * 1000

print(f"Lookup time -> List: {list_time:.4f} ms | Set: {set_time:.6f} ms")
