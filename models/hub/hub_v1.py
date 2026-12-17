import Part
from FreeCAD import Vector
import numpy as np
from FreeCAD import Base



HUB_LEN     = 10
HUB_RAD     = 13

NOT_RAD     = 12
NOT_THK     = 2
NOT_OFF     = 9.2

SLOT_LEN    = 6
SLOT_WID    = 3

POLE_RAD    = 0.95
POLE_LEN    = 8

NUM         = 12


pole = Part.makeCylinder(POLE_RAD, POLE_LEN, Vector(0, 0, 0))
pole.translate(Base.Vector(0,0,HUB_LEN-POLE_LEN))

hub = Part.makeCylinder(HUB_RAD, HUB_LEN, Vector(0, 0, 0))
hub=hub.cut(pole)

# Arch to go in the hub
not_out = Part.makeCylinder(NOT_RAD, HUB_LEN, Vector(0, 0, 0))
not_in = Part.makeCylinder(NOT_RAD-NOT_THK, HUB_LEN, Vector(0, 0, 0))
not_in=not_out.cut(not_in)
p1 = App.Vector(0,         0,                0) 
p2 = App.Vector(NOT_RAD,   NOT_RAD-NOT_OFF,  0)
p3 = App.Vector(NOT_RAD,   NOT_RAD,          0)
p4 = App.Vector(-NOT_RAD,  NOT_RAD,          0)
p5 = App.Vector(-NOT_RAD,  -NOT_RAD,         0)
p6 = App.Vector(NOT_RAD,   -NOT_RAD,         0)
p7 = App.Vector(NOT_RAD,   -NOT_RAD+NOT_OFF, 0)
wire = Part.makePolygon([p1, p2, p3, p4, p5, p6, p7, p1])
face = Part.Face(wire)
not_cut = face.extrude(App.Vector(0, 0, HUB_LEN))
not_in=not_in.cut(not_cut)

slot = Part.makeBox(HUB_RAD-NOT_RAD+NOT_THK, SLOT_WID, SLOT_LEN)
slot.translate(Base.Vector(NOT_RAD-NOT_THK,-SLOT_WID/2,0))

# Make cuts
for i in range(NUM):
   axis = Vector(0, 0, 1)
   point = Vector(0, 0, 0)
   
   not_in.rotate(point, axis, 360/NUM)
   slot.rotate(point, axis, 360/NUM)
   
   hub=hub.cut(not_in) 
   hub=hub.cut(slot)

Part.show(hub)
