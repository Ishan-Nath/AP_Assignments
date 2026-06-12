import sys
import gc

# Enable garbage collector debugging
gc.set_debug(gc.DEBUG_SAVEALL)

# -----------------------------
# Node Class
# -----------------------------
class Node:
    def __init__(self, name):
        self.name = name
        self.link = None

    def __del__(self):
        print(f"{self.name} is being destroyed")


# -----------------------------
# Create Objects
# -----------------------------
A = Node("Node A")
B = Node("Node B")

# Create Circular Reference
A.link = B
B.link = A

print("Cycle created:")
print(f"A -> {A.link.name}")
print(f"B -> {B.link.name}")

# -----------------------------
# Check Reference Counts
# -----------------------------
print("\nReference Counts:")
print("Ref count of A:", sys.getrefcount(A))
print("Ref count of B:", sys.getrefcount(B))

# -----------------------------
# Store IDs for Investigation
# -----------------------------
a_id = id(A)
b_id = id(B)

# -----------------------------
# Delete Direct References
# -----------------------------
del A
del B

print("\nDeleted A and B variables.")

# -----------------------------
# Investigation Before GC
# -----------------------------
print("\nObjects still exist because of cyclic references.")

found_a = False
found_b = False

for obj in gc.get_objects():
    if id(obj) == a_id:
        found_a = True
    if id(obj) == b_id:
        found_b = True

print("Node A still in memory:", found_a)
print("Node B still in memory:", found_b)

# -----------------------------
# Force Garbage Collection
# -----------------------------
print("\nRunning Garbage Collector...")

unreachable = gc.collect()

print("Unreachable objects collected:", unreachable)

# -----------------------------
# Investigation After GC
# -----------------------------
found_a = False
found_b = False

for obj in gc.get_objects():
    if id(obj) == a_id:
        found_a = True
    if id(obj) == b_id:
        found_b = True

print("\nAfter Garbage Collection:")
print("Node A still in memory:", found_a)
print("Node B still in memory:", found_b)