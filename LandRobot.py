from Robot import Robot

# sub class
class LandRobot(Robot):

    def __init__(self, name, wheels_or_legs="legs", **kwargs):
        super().__init__(name, **kwargs)
        self.wheels_or_legs = wheels_or_legs


# leaf class
class SolarLand(LandRobot):

    def __init__(self, name, max_wattage, is_on=False):
        super().__init__(name, is_on=is_on)
        self.max_wattage = max_wattage

    def move(self):
        print(f"{terminator.name} fires a high-energy Solar Beam Strike from the ground!\n")

    def __str__(self):
        return (f"Max wattage: {self.max_wattage} watts")
    

terminator = SolarLand("Terminator", 20000, True)