from pathlib import Path
script_dir = Path(__file__).resolve().parent

# Build the path to your file
file_path = script_dir / "1_data.txt"

# Open and read the file
with file_path.open("r", encoding="utf-8") as f:
  data = f.read()



# convert to ints
values = []
for i in data.splitlines():
    values.append(int(i))

freq = {}
for value in values:
    freq[value] = freq.get(value, 0) + 1

top_three = sorted(
    freq.items(), key=lambda item: item[1], reverse=True)[:3]  

print("top three", top_three)
for value, count in top_three:
    print(f"{value}: {count} times")

# multiply all the vals in top three that have either a 7, 6 or 5 count
print(top_three[-1])

for k,v in top_three:
    print(k,v)

prod = 1

for _,v in top_three:
    if v == 7 or v == 6 or v == 5:
        prod *= v    
print("product of the top three most occurring values (including tied cases)", prod)

# === PART 2 ===

# pull from pre-existing code 
# sort the dict with lowest first
lowest_three = sorted(
    freq.items(), key=lambda item: item[1], reverse=False)[:3]
print("Lowest three", lowest_three)

prod2 = 1
for k,v in lowest_three:
    prod2 *= k

print("product of the lowest three most occurring values (including tied cases)", prod2)