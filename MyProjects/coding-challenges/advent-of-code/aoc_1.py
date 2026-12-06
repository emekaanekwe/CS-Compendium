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


"""
# make dict of get frequency each val appears in vals list
freq = {}
for vals in vals:
    freq[vals] = freq.get(vals, 0) + 1

# extract the three vals that occur the most
most = sorted(set(freq.values()))[-1]
print("most", most)
second_most = sorted(set(freq.values()))[-2]
third_most = sorted(set(freq.values()))[-3]

# extract the three keys, from the vals, that occur most often
def extract_dict_value_freq(n:list):
    print("starting")
    num_of_vals = len(n)
    key_output = []
    for i in n:
        if i not in freq.values():
            print("not here")
            return False
        else:
            print("inner")
            key_output.append(next((k for k, v in freq.items() if v == i), None))
            print(key_output)
    print(f"the {num_of_vals} keys with the highest values: ", )
    return key_output

output = extract_dict_value_freq([most, second_most, third_most])

# multiply the three keys together
prod = 1
for i in range(len(output)):
    prod *= output[i]
    print(prod)


# count frequencies
count = 0
for i in range(len(freq)):
    for key, val in freq.items():
        if key == freq[key]+1:
            freq[key] += 1

        

# get two highest values in list
vals.sort()

print(vals)

highest = vals[-3:]

print(highest)
    
# === SB ===

kvd = {1:11, 2:12, 3:13, 2:14}
print(kvd)

print(vals)

"""