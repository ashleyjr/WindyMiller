import Part
import math
from FreeCAD import Base
import Draft
import sys



# Probe 
probe = Part.makeCylinder(1,1)
Part.show(probe)