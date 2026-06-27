from Robot import Robot

# sub class
class AirRobot(Robot):

    def __init__(self, name, flight=True, **kwargs):
        super().__init__(name, **kwargs)
        self.flight = flight


# leaf class
class RocketAir(AirRobot):

    def __init__(self, name, fuel_burn_rate, is_on=False):
        super().__init__(name, is_on=is_on)
        self.fuel_burn_rate = fuel_burn_rate

    def move(self):
        print(f"{r2d2.name} launches into the sky using Rocket Booster Burn!")

    def __str__(self):
        return (f"Fuel burn rate: {self.fuel_burn_rate} kg/sec")


# leaf class
class PropellerAir(AirRobot):

    def __init__(self, name, wing_count, is_on=False):
        super().__init__(name, is_on=is_on)
        self.wing_count = wing_count

    def move(self):
        print(f"{wall_e.name} lifts off into the air with a Propeller Blade Strike!")

    def __str__(self):
        return (f"Wing count: {self.wing_count} wings")


r2d2 = RocketAir("R2D2", 2500, True)
wall_e = PropellerAir("Wall-E", 2, True)