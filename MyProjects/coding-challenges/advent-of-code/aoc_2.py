"""
=== Idenify the integer that is the distance 
the robot needs to travel in order to get to 
the desired waypoint===

1. extract input data
2. organize and/or restructure data based on needs 
3. write logic that does the task
4. write tests
"""
# get input data
from pathlib import Path
script_dir = Path(__file__).resolve().parent

# Build the path to your file
file_path = script_dir / "2_data.txt"

# Open and read the file
with file_path.open("r", encoding="utf-8") as f:
  data = f.read()

# identify data type
print(type(data))

def total_distance(program: str, colors: str = "roygbv") -> int:
    n = len(colors)
    index = {color: i for i, color in enumerate(colors)}  # r→0, o→1, ...

    current = 0          # current color: start on red
    total = 0
    for ch in program:
        t = index[ch]                      # target color
        total += ((t - current - 1) % n) + 1     # distance for this instruction
        current = t                              # robot now stands on t
    return total


# Checks
assert total_distance("obbvb") == 16
assert total_distance("gor", "rogy") == 8
assert total_distance("rrr", "rogy") == 12
assert total_distance("yyy", "rogy") == 11

# input to print output
print(total_distance(data))

# =======================================================================================
'''logic
NOTE: starts at red
I1) 
create proxy DS to compare

set constraint where can only go from red to orange to yellow, etc.

scan the stirng from index n to m
    create counter
    
I2) break string up using 'r' as delimiter. when 

I3) each letter has a counting index

r o g y
_ _ _ _  always starts at r

given the starting point,the next letter determines the next

ex: gor 
sol: r -> g = 2, g -> o = 3, o -> r = 3 = 8

g at state 1 is 2
so now at g, we have _ _, 
but passing y to o, back to _ _ _ 3
from o to r, back to _ _ _

for each letter used, shorten list

we know: r: _ _ _ _, o: _ _ _, g: _ _, y: _
assign as L = r = 4, o = 3, g = 2, y = 1
so -> g': _ _ (g-r) -> o': _ _ _ (g-o) -> o': _ _ _ (o-r)

r+o+g+y = 10 = L
10 - o = 7
7 - r = 3

g L  r
2+10-4 = 8

10 - g = 8
==rogy==

r   o    g   y
2   1    1   2

yyy: 9
2   2   2 (+3: r + 1)

ygr: 8
2   1   2 (+3 from r + 1)

ggg: 10
rogyrogyrog - r

1   1   1 (+7: )



---
L    r  o   g   y
10   4  3   2   1

oyg: 6

3   1   2 

ygr: 8
1   2   4 (+1)

1 + 2 + 4 = 7 + (4-3) = 8
10 - 1 - 2 - 4 = 3 (+5)
yyy: 9
1   1   1 (+6)
1 + 1 + 1 = 3 + (4+3+2) 
10 - 1 - 1 - 1 = 7 (+2)

rrr: 8
4   4   4 (-4)
10-4-4-4 (+ 4) = 6

 
 
-8+g+(sum(L)-o)-r) = 0

-8+g+((10-o)-r) = 0
((a-b)-c) = (a-c-b)
-8+g= -(10-o-r)
'''

'''
# modular distance

At state s, 
for each pair of colors where  is the color the robot is on and t is the color the robot must go and n is the total number of colors
    get the val of t
    get val of c
    calculate ((t-c-1)%n)+1
    store as += int

ex:
rgb 
r=0, g=1, b=2
n=3

get gbbr

#r=0
#o=1
#y=2
#g=3
#b=4
#v=5

waypoints = {"r":0,"o":1,"y":2, "g":3, "b":4, "v":5} # len 3


input = "rygobvr" # len 7

way_keys = list(waypoints.keys())
way_values = list(waypoints.values())
print("way k, v:", way_keys, way_values)
total_colors = len(way_keys) 
print(total_colors)

#print("d(c,t):",((((waypoints[2]) - waypoints[1] - 1)%total_colors) +1))

# suppose: robot at y of the trip
#           then we need where it came from: r -> y
#index = 0
#while index < len(input):
#    for i in way_keys:
#        if input[index] == i:
#            print(i, True)
#            print()
#        else:
#            print(i, False)
#    index += 1





for i in input: # 
    for j in range(len(way_keys)):
        print(f"{i} {j}:")
        if i == j:
            print(f"{i} {j} true:")
            t = waypoints.get(i)
            print("t", t)

            
            
        else:
            continue
            print(f"{i} {j} false")
        index += 1
         
 
    
#print("total", total)
#for i in range(1, 3):
#    print("range 1,3:", i )
#    print((((waypoints[i + 1]) - waypoints[i] - 1) % total_colors) + 1)


#for i in range(1, len(way_list)):
#    print("i", i)
#    print((((waypoints[i+1]) - waypoints[i] - 1)%total_colors) +1)
    
        

'''