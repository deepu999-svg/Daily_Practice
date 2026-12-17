from collections import defaultdict, Counter

print("=== 1. CREATION & KEY RULES ===")
empty_dict = {}
user = {
    "id": 101,
    "name": "Deepak",
    "role": "Developer",
    "skills": ["Python", "FastAPI"]        # Values can be ANY type (even lists/dicts)
}
from_pairs = dict([("a", 1), ("b", 2)])    # From list of tuples
from_keys = dict.fromkeys(["x", "y", "z"], 0)

# Keys MUST be immutable (hashable). Tuples work; lists raise TypeError.
grid = {(0, 0): "Origin", (1, 2): "Target"}

print("User dict:", user)
print("From keys:", from_keys)
print("Tuple key lookup:", grid[(1, 2)])


print("\n=== 2. ACCESSING VALUES (BRACKETS vs .get()) ===")
print("Direct lookup:", user["name"])

# CRITICAL TRAP: Missing key with [] raises KeyError; .get() returns None or a default
try:
    print(user["email"])
except KeyError as e:
    print("Blocked missing key with []:", e)

print("Safe lookup with .get():", user.get("email"))
print("Safe lookup with default:", user.get("email", "not_provided@example.com"))


print("\n=== 3. ADDING, UPDATING & MERGING ===")
user["email"] = "deepak@example.com"       # Add new key-value pair
user["role"] = "Full-Stack Developer"      # Overwrite existing key

# .setdefault() inserts ONLY if the key does not already exist
user.setdefault("role", "Intern")          # Ignored because "role" exists
user.setdefault("active", True)            # Added because "active" is missing

# Merging dictionaries (Python 3.9+ union operator | )
extra_info = {"city": "Hyderabad", "role": "Backend Engineer"}
merged_user = user | extra_info            # Creates a NEW dict; right side wins conflicts

print("Updated user:", user)
print("Merged user role:", merged_user["role"])


print("\n=== 4. REMOVING ELEMENTS ===")
temp = {"a": 1, "b": 2, "c": 3, "d": 4}

popped_val = temp.pop("b")                 # Removes key & returns value (accepts default)
missing_pop = temp.pop("z", "Not Found")   # Safe pop without KeyError
last_item = temp.popitem()                 # Removes & returns last inserted (key, value) tuple
del temp["a"]                              # Delete by key

print("Popped 'b':", popped_val)
print("Safe pop 'z':", missing_pop)
print("Popped last item:", last_item)
print("Remaining temp:", temp)


print("\n=== 5. ITERATING OVER KEYS, VALUES & ITEMS ===")
scores = {"Alice": 92, "Bob": 85, "Charlie": 96}

print("Keys:", list(scores.keys()))
print("Values:", list(scores.values()))

for student, score in scores.items():
    print(f"  {student} -> {score}")


print("\n=== 6. NESTED DICTIONARIES (JSON-STYLE DATA) ===")
api_response = {
    "status": 200,
    "data": {
        "user": {"username": "dev_01", "verified": True},
        "tasks": ["Setup DB", "Build API"]
    }
}
# Chained lookup
first_task = api_response["data"]["tasks"][0]
print("First task from nested dict:", first_task)


print("\n=== 7. DICTIONARY COMPREHENSIONS & COLLECTIONS HELPERS ===")
# Syntax: {key_expr: val_expr for item in iterable if condition}
nums = [1, 2, 3, 4, 5]
squares_map = {n: n ** 2 for n in nums if n % 2 != 0}
print("Odd squares dict:", squares_map)

# Inverting keys and values
inverted = {v: k for k, v in scores.items()}
print("Inverted scores:", inverted)

# Bonus: Counter & defaultdict for grouping/counting without manual key checks
word = "banana"
letter_counts = Counter(word)
print("Letter counts:", dict(letter_counts))

grouped = defaultdict(list)
for role, person in [("dev", "Asha"), ("ops", "Ravi"), ("dev", "Kiran")]:
    grouped[role].append(person)
print("Grouped by role:", dict(grouped))
