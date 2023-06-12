#!/usr/bin/python

import sys
from src.SimpleNN import SimpleNN as nn

if len(sys.argv) < 2 or len(sys.argv) > 3:
  print("Error: usage: "+sys.argv[0]+" <filename.pth>")
  exit(1)
  
n = nn.load(sys.argv[1])
array = n.printCArray()

if len(sys.argv) == 2:
  print(array)
elif len(sys.argv) == 3:
  print("Creating C-Header file '"+sys.argv[2]+"'")
  with open(sys.argv[2], "w") as header:
    header.write("#pragma once\n\n")
    header.write(array)
    
