import Part
from FreeCAD import Vector
import numpy as np
from FreeCAD import Base

STEPS       = 20
OUT_RAD_BOT = 5
OUT_RAD_TOP = 3
IN_RAD_BOT  = 6
IN_RAD_TOP  = 7
IN_OFF      = -3
HEIGHT      = 3

# Main body

out_s = np.linspace(OUT_RAD_BOT, OUT_RAD_TOP, STEPS)
in_s = np.linspace(IN_RAD_BOT, IN_RAD_TOP, STEPS)
hs = np.linspace(0, HEIGHT, STEPS)
for o,i,h in zip(out_s,in_s,hs):
   outer = Part.makeCylinder(o, h, Vector(0, 0, 0))
   inner = Part.makeCylinder(i, h, Vector(0, 0, 0))
   inner.translate(Base.Vector(IN_OFF,0,0))
   outer=outer.cut(inner)
   Part.show(outer)

## Concave cut
#cut = Part.makeCylinder(16, 12, Vector(12, 8, -1))
#
## Kidney shape
#kidney = outer.cut(cut)
#
#Part.show(kidney)