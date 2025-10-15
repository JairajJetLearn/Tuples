a = ("Andrew", 55)

# Tuples are immutable which means their elements cannot be changed, added or removed once created
# Elements have a fixed order and can be accessed using indices (index values)
# Allows duplicates, same value multiple times

#The line below is called packing
address = ("Clermont Avenue", "Nottingham", "England")

for i in address:
    print(i, end=" ")

print("\n")

street_name, city, country = address

# This is called unpacking, each element of the tuple is assigned to a separate variable

print(city)

h = "dog", 9, True, "sign"

print(h)

#Nested tuple

g = ((1,2,3), (4,5,6))

print(g[0][0])

#Tuple slicing

j = ('p', 'r', 'o', 'g', 'r', 'a', 'm')

print(j[0:4])