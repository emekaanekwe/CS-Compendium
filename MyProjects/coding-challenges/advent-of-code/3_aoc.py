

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

# =================================================

# read file
from pathlib import Path
import numpy as np
script_dir = Path(__file__).resolve().parent
print(script_dir)

# Build the path to your file
file_path = script_dir / "3_data.txt"

with file_path.open("r", encoding="utf-8") as f:
  data = f.read()

#print(data)

new_line_indices = [i for i, char in enumerate(data) if char == "\n"]
print(new_line_indices)
print(len(new_line_indices))

data_split = data.split()

# convert into grid using list comprehension of tuples
grid_tuple = tuple(((x, y), data_split[x][y]) for x in range(len(data_split)) for y in range(len(data_split)))


#print(grid_tuple)
print(type(grid_tuple))
# output tuple to a file for observation

with open(str(script_dir) + "/output.txt", "w", encoding="utf-8") as text:
    text.write(str(grid_tuple))
        

