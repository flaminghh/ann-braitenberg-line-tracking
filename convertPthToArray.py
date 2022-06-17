#!/usr/bin/python

import sys
from src.SimpleNN import SimpleNN as nn

if len(sys.argv) != 2:
  print("Error: usage: "+sys.argv[0]+" <filename.pth>")
  exit(1)

n = nn.load(sys.argv[1])
n.printCArray()
