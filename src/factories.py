from terminal_game import TerminalGameBase
from input_handler import CmdInputHandler, RaspiInputHandler
from sound_handler import SimpleAudioHandler

def create_cmd_game():
    input_handler = CmdInputHandler()
    sound_handler = SimpleAudioHandler()
    return TerminalGameBase(input_handler, sound_handler)

def create_raspi_game(buttons, trinket_trigger):
    from hardware_handler import RaspiHardwareHandler
    input_handler = RaspiInputHandler(buttons)
    sound_handler = SimpleAudioHandler()
    hardware_handler = RaspiHardwareHandler(trinket_trigger)
    return TerminalGameBase(input_handler, sound_handler, hardware_handler)