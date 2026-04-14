class Device:
    def __init__(self, name):
        self.name = name

class Sensor(Device):
    def __init__(self, name, unit):
        super().__init__(name)
        self.unit = unit
        self.value = 0

    def read(self):
        return f"{self.value} {self.unit}"

class Actuator(Device):
    def __init__(self, name):
        super().__init__(name)
        self.active = False

    def set_state(self, status: bool):
        self.active = status
        state_str = "ON" if status else "OFF"
        print(f"[SYSTEM LOG] {self.name} is now {state_str}")