class RaspiHardwareHandler:
    def __init__(self, trinket_trigger):
        self.trinket_trigger = trinket_trigger
    def on_success(self):
        self.trinket_trigger.on()