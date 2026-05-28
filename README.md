# Team Ultraforce Badguy

You are spending your summer interning for Dr. Robobrain in his secret island laboratory.  With a disarming British accent, he asks you to draw up plans for his most ambitious world domination scheme yet: a robot army called Team Ultraforce Badguy.

> __Before you start coding__, diagram out your class hierarchy on paper.  It will save you from rewrites later.

## Requirements

1. Create a base `Robot` class with:
   - Attributes: `name`, `is_on` (default `False`)
   - Methods: `turn_on()`, `turn_off()`, `attack()`, `move()`

2. Create three subclasses — `AirRobot`, `SeaRobot`, `LandRobot` — that each inherit from `Robot` and override `move()` to print something appropriate (e.g. "Flies through the sky", "Cruises across the water", "Rolls across the terrain").

3. Add the following sub-subclasses:
   - `RocketAir` and `PropellerAir` inherit from `AirRobot`
   - `SurfaceSea` and `SubmarineSea` inherit from `SeaRobot`
   - `SolarLand` inherits from `LandRobot`

   Each leaf class should add at least one unique attribute or method (e.g. `max_altitude`, `dive_depth`, `solar_panels`).  Use `super().__init__(...)` in your constructors.

4. In `main.py` (or at the bottom of `ufb.py`), instantiate at least one of every leaf subclass, turn each one on, and call `move()` and `attack()`.

## Things to think about
- Which attributes belong on `Robot` itself, and which belong further down the tree?
- When `RocketAir` inherits from `AirRobot`, does it need its own `__init__`, or can it reuse `AirRobot`'s?
- What happens if you forget to call `super().__init__(...)` in a subclass constructor?

## Stretch
- **Multiple inheritance**: build a `SeaplaneRobot` that inherits from **both** `AirRobot` and `SeaRobot`.  Override `move()` to print something like "Takes off from water".  Print `SeaplaneRobot.__mro__` and trace which parent's methods Python looks at first.
- **MRO collision**: give two parents a method with the same name (e.g. both `AirRobot` and `SeaRobot` define `cruise()` differently).  Have your `SeaplaneRobot` call the non-default parent's version using a direct class reference (e.g. `SeaRobot.cruise(self)`).
- Then create your army, turn the lights off in your room, tape your class diagram to the wall, and laugh maniacally while overexplaining your plans to your empty room.

> Stuck? Have a code error? Use the ["4 Before Me"](https://docs.google.com/document/d/1nseOs5oabYBKNHfwJZNAR7GlU0zkZxNagsw63AD7XV0/edit) debugging checklist to help you solve it!
