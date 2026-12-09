import Part
from FreeCAD import Vector
import numpy as np
from FreeCAD import Base

STEPS       = 50
OUT_RAD_BOT = 5
OUT_RAD_TOP = 4
IN_RAD_BOT  = 7
IN_RAD_TOP  = 8
IN_OFF      = -6
HEIGHT      = 3
THK         = 0.5

for out_n_in in [False, True]:
   
   # Curves edge
   t = np.linspace(0, 1, STEPS)
   curve = t ** 3
   out_s = -(out_n_in * THK) + OUT_RAD_BOT + (OUT_RAD_TOP - OUT_RAD_BOT) * curve 
   in_s  = (out_n_in * THK) + IN_RAD_BOT  + (IN_RAD_TOP  - IN_RAD_BOT)  * curve 
   hs = np.linspace(0, HEIGHT, STEPS)

   # Don't cut top one
   if out_n_in:
      hs = hs[:-1]

   # Shapes
   shapes = []
   for o,i,h in zip(out_s,in_s,hs):
      outer = Part.makeCylinder(o, h, Vector(0, 0, 0))
      inner = Part.makeCylinder(i, h, Vector(0, 0, 0))
      inner.translate(Base.Vector(IN_OFF,0,0))
      outer=outer.cut(inner)
      shapes.append(outer.cut(inner))

   shell = shapes[0].multiFuse(shapes[1:])
   shell = shell.removeSplitter()

   if not out_n_in:
      scoop = shell
   else:
      scoop=scoop.cut(shell)

Part.show(scoop)
