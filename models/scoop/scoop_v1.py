import Part
from FreeCAD import Vector
import numpy as np
from FreeCAD import Base

STEPS       = 100
DIFF        = 10
OUT_RAD_BOT = 30
OUT_RAD_TOP = OUT_RAD_BOT - DIFF
IN_RAD_BOT  = 48
IN_RAD_TOP  = IN_RAD_BOT + DIFF
IN_OFF      = -40
HEIGHT      = 10
THK         = 2
ARM_LEN     = 50
ARM_THK     = 2
ARM_WID     = 2.5
MID_POS     = OUT_RAD_BOT - 10 
HUB_LEN     = 8
HUB_RAD     = 12
HUB_THK     = 1.7
HUB_CNT     = MID_POS-ARM_LEN-HUB_RAD+HUB_THK
HUB_OFF     = 9.5

# Arch to go in the hub
hub_out = Part.makeCylinder(HUB_RAD, HUB_LEN, Vector(0, 0, 0))
hub_in = Part.makeCylinder(HUB_RAD-HUB_THK, HUB_LEN, Vector(0, 0, 0))
hub=hub_out.cut(hub_in)
hub.translate(Base.Vector(HUB_CNT,0,0))
hub.rotate(Base.Vector(0,0,0),Base.Vector(1,0,0),90)
hub.translate(Base.Vector(0,0,HEIGHT/2))
hub.translate(Base.Vector(0,HUB_LEN/2,0))
p1 = App.Vector(HUB_CNT,         -HUB_LEN/2, HEIGHT/2)
p2 = App.Vector(HUB_CNT+HUB_RAD, -HUB_LEN/2, (HEIGHT/2)+HUB_RAD-HUB_OFF)
p3 = App.Vector(HUB_CNT+HUB_RAD, -HUB_LEN/2, (HEIGHT/2)+HUB_RAD)
p4 = App.Vector(HUB_CNT-HUB_RAD, -HUB_LEN/2, (HEIGHT/2)+HUB_RAD)
p5 = App.Vector(HUB_CNT-HUB_RAD, -HUB_LEN/2, (HEIGHT/2)-HUB_RAD)
p6 = App.Vector(HUB_CNT+HUB_RAD, -HUB_LEN/2, (HEIGHT/2)-HUB_RAD)
p7 = App.Vector(HUB_CNT+HUB_RAD, -HUB_LEN/2, (HEIGHT/2)-HUB_RAD+HUB_OFF)
wire = Part.makePolygon([p1, p2, p3, p4, p5, p6, p7, p1])
face = Part.Face(wire)
hub_cut = face.extrude(App.Vector(0, HUB_LEN, 0))
hub=hub.cut(hub_cut)

# Arm
p1 = App.Vector(MID_POS-ARM_LEN, -ARM_THK/2, (HEIGHT/2)+(ARM_WID/2))
p2 = App.Vector(MID_POS-ARM_LEN, -ARM_THK/2, (HEIGHT/2)-(ARM_WID/2))
p3 = App.Vector(MID_POS,         -ARM_THK/2, 0)
p4 = App.Vector(MID_POS,         -ARM_THK/2, HEIGHT)
wire = Part.makePolygon([p1, p2, p3, p4, p1])
face = Part.Face(wire)
arm = face.extrude(App.Vector(0, ARM_THK, 0))

for out_n_in in [False, True]:
   
   # Curves edge
   t = np.linspace(0, 1, STEPS)
   curve = t ** 3
   out_s = -(out_n_in * THK) + OUT_RAD_BOT + (OUT_RAD_TOP - OUT_RAD_BOT) * curve 
   in_s  = (out_n_in * THK) + IN_RAD_BOT  + (IN_RAD_TOP  - IN_RAD_BOT)  * curve 
   hs = np.linspace(0, HEIGHT, STEPS)

   # Don't cut top one
   if out_n_in:
      l = THK / (HEIGHT / STEPS)
      l = round(l)
      hs = hs[:-l]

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
      arm=arm.cut(shell)

Part.show(hub)
Part.show(arm)
Part.show(scoop)
