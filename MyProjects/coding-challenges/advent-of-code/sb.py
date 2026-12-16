# read file
from pathlib import Path
import numpy as np
script_dir = Path(__file__).resolve().parent
print(script_dir)

# Build the path to your file for scanning
file_path = script_dir / "3_proxy_data.txt"

with file_path.open("r", encoding="utf-8") as f:
  data = f.read()

# convert str into list with \n as new row
data_split = data.split()
print(len(data_split))

# transform list into tuple of coordinates for cooresponding char
grid_tuple = tuple(((x, y), data_split[x][y]) for x in range(len(data_split)) for y in range(len(data_split)))
#print(grid_tuple)

with open(str(script_dir) + "/output.txt", "w", encoding="utf-8") as text:
    text.write(str(grid_tuple))
