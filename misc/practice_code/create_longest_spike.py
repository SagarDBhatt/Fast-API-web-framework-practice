numbers = [1,3,5,2,2,4,4]

max=numbers[0]
longest = 0

# find max
for i in numbers:
    if i > max:
        max = i

# find freq of each element:
elements: dict[int, int] = {}

# for i in numbers:
#     if i in elements:
#         elements[i] += 1
#     else:
#         elements[i] = 1

for i in numbers:
    elements[i] = elements.get(i, 0) + 1

unique: set[int] = set()
unique = set(numbers)
print(unique)

for i in unique:
    if i != max and elements[i] > 1:
        longest += 2
    else:
        longest+=1

print(elements)
print(max)
print(longest)