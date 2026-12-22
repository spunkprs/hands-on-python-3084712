NAMES = ["John", "Paul", "George", "Ringo"]
AGES = [20, 21, 22, 23]

i = 0
for name in NAMES:
    print(name)

for name, age in zip(NAMES, AGES):
    print(f"{name} {age}")

for name in reversed(NAMES):
    print(name)

for i in range(5):
    print(i)

# enumerate
#creates copy of the list in reverse order
names_copy_reverse = NAMES[::-1]

for i, name in enumerate(names_copy_reverse):
    print(f"{i} {name}")

for i, name in enumerate(NAMES):
    print(f"{i} {name}")