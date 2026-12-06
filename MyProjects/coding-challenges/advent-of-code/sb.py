s = "923\n412"

vals = []
for i in s.splitlines():
    vals.append(int(i))

print(vals, type(vals), type(vals[0]))

    
#for line in data.splitlines():
#  numbers = [int(num) for num in line.split()]
#  print(numbers)

with open("1_data.txt", "r", encoding="utf-8") as file:
    values = [int(line) for line in file]

freq = {}
for value in values:
    freq[value] = freq.get(value, 0) + 1

top_three = sorted(
    freq.items(), key=lambda item: item[1], reverse=False)[3:]

for value, count in top_three:
    print(f"{value}: {count} times")