from Robot import Robot

# sub class
class SeaRobot(Robot):

    def __init__(self, name, waterproof=True, **kwargs):
        super().__init__(name, **kwargs)
        self.waterproof = waterproof


# leaf class
class SurfaceSea(SeaRobot):

    def __init__(self, name, vessel_type, is_on=False):
        super().__init__(name, is_on=is_on)
        self.vessel_type = vessel_type

    def move(self):
        print(f"{roz.name} deploys a massive Cargo Pod Smash across the waves!")

    def __str__(self):
        return (f"Vessel type: {self.vessel_type}")


# leaf class
class SubmarineSea(SeaRobot):

    def __init__(self, name, max_depth, is_on=False):
        super().__init__(name, is_on=is_on)
        self.max_depth = max_depth

    def move(self):
        print(f"{submarauder.name} fires a Torpedo Blast from the deep ocean trenches!")

    def __str__(self):
        return (f"Max depth: {self.max_depth} feet")
    

roz = SurfaceSea("Roz 7134", "Cargo pod", True)
submarauder = SubmarineSea("Submarauder", 36000, True)