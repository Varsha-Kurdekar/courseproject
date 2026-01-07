import sys

if len(sys.argv) < 4:
    print("Usage: python project.py <name> <age> <urgency>")
    sys.exit(1)

name = sys.argv[1]
age = int(sys.argv[2])
urgency = sys.argv[3]

print("\n--- Queue Status ---")

if age >= 60 or urgency.lower() == "yes":
    print("Name:", name)
    print("Priority: HIGH")
else:
    print("Name:", name)
    print("Priority: NORMAL")