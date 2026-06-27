from Robot import Robot
from AirRobot import AirRobot, RocketAir, PropellerAir
from SeaRobot import SeaRobot, SurfaceSea, SubmarineSea
from LandRobot import LandRobot, SolarLand

r2d2 = RocketAir("R2D2", 2500, True)
wall_e = PropellerAir("Wall-E", 2, True)
roz = SurfaceSea("Roz 7134", "Cargo pod", True)
submarauder = SubmarineSea("Submarauder", 36000, True)
terminator = SolarLand("Terminator", 20000, True)

r2d2.display()
print(r2d2)
r2d2.move()

wall_e.display()
print(wall_e)
wall_e.move()

roz.display()
print(roz)
roz.move()

submarauder.display()
print(submarauder)
submarauder.move()

terminator.display()
print(terminator)
terminator.move()