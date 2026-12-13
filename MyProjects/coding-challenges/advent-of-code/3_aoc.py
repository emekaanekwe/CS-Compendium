'''
###
###
###     9 instances

####
####
####
####    17

#####
#####
#####
#####
##### 30 instances
'''

'''could do:
0. initialize a direction dict
0. place grid in a tuple of ((x,y), char)
1. get to a # (#1)
2. go south
3. if reach a # (#2), then go back to #1, otherwise go to step 9
4. go east
5. if reach a # (#3), then go back to #1, otherwise go to step 9
6. go south
7. if reach a # (#4), then go back to #1
    6.1 this will require len(east) * x logic
7. add 1 to number of squares found
8. re-do steps 2-7 until options exhausted
9. reassign #1 as non-usable for the rest of the program
'''

"""proxy data (as string literals)"""

proxy0 = "..#.#.#.."

proxy1 = ("..#", 
          ".#.", 
          "#..", )

proxy2 = (".##.", 
          ".##.",
          "....",
          "....")

proxy3 = ("....",
          "###.",
          "###.",
          "###.")

# read file
from pathlib import Path
import numpy as np
script_dir = Path(__file__).resolve().parent

# Build the path to your file
file_path = script_dir / "3_data.txt"

with file_path.open("r", encoding="utf-8") as f:
  data = f.read()

#print(data)
print(type(data))


# convert into grid using dict
grid = {}
grid[0] = 1
print(grid)

# convert into grid using tuples


grid_size = 3
grid_world = tuple((x, y) for x in range(len(proxy1)) for y in range(len(proxy1)))
print("proxy1", proxy1)
#grid_tuple = tuple(((x,y),z) for x in range(len(proxy1)) for y in range(len(proxy1)) for z in proxy1)
proxy1 = ("..#", 
          ".#.", 
          "#..", )
l = []
#grid_tuple = tuple(((r,c), x[y]) for r in range(len(proxy1)) for c in range(len(proxy1)) for x in proxy1 for y in range(len(proxy1)))
t = tuple((row, col) for row in range(len(proxy1)) for col in range(len(proxy1)))
print(t)
for row in range(len(proxy1)):
    for col in range(len(proxy1)):
        grid_tuple = tuple(((row, col), x[y]) for x in proxy1 for y in range(len(proxy1)))
        
print("grid tuple",grid_tuple)    

print(grid_world)
num_agents = 1

# use q table to insert # and . chars

q_tables = [np.full(shape=(3,3), fill_value=".", dtype=str) 
                for _ in range(num_agents)]




print("q table:", q_tables)