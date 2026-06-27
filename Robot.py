# Base class
class Robot:
    def __init__(self, name, is_on=False):
        self.name = name
        self.is_on = is_on

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def attack(self):
        print(f"We ride at dawn!\n")

    def move(self):
        print("Onward")

    def display(self):
        print(f'\nName: {self.name}\nOn/off: {self.is_on}')
    



###                 Things to Think About:
# ______________________________________________________________

# 1. Which attributes belong on Robot itself, and which belong 
#    further down the tree?

#    «  Attributes 'name' and 'is_on=False' belong on the Robot 
#       class, and the other attributes belong further down the 
#       tree.


# 2. When RocketAir inherits from AirRobot, does it need its 
#    own __init__, or can it reuse AirRobot's?

#    «  Each subclass will need its own '__init__'.


# 3. What happens if you forget to call super().__init__(...) in 
#    a subclass constructor?

#    «  It will raise an error.