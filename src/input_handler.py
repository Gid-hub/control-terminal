from terminal_platform import is_raspberry_pi, is_linux

class CmdInputHandler:
    def get_key(self, stdscr):
        key = stdscr.getch()

        # Support for 'white' keyboard numpad
        if key == ord('5'):
            return 258  # curses.KEY_DOWN
        if key == ord('2'):
            return 259  # curses.KEY_UP
        if key == ord('4'):
            return 260  # curses.KEY_LEFT
        if key == ord('6'):
            return 261  # curses.KEY_RIGHT
        if key == ord('1'):
            return 10   # Enter key
        if key == ord('3'):
            return 10   # Enter key
        return key

class RaspiInputHandler:
    input_handler = CmdInputHandler()
    def __init__(self):
        from gpiozero import Button
        buttons = [Button(20), Button(16), Button(12), Button(13), Button(6), Button(5)]
        self.buttons = buttons  # [up, down, left, right, enter, quit]

    def get_key(self, stdscr):
        # Check GPIO buttons first
        if self.buttons[0].is_pressed:
            return 258  # curses.KEY_DOWN
        if self.buttons[1].is_pressed:
            return 259  # curses.KEY_UP
        if self.buttons[2].is_pressed:
            return 260  # curses.KEY_LEFT
        if self.buttons[3].is_pressed:
            return 261  # curses.KEY_RIGHT
        if self.buttons[4].is_pressed:
            return 10   # Enter key
        if self.buttons[5].is_pressed:
            return 113  # 'q' for quit

        # Fallback to keyboard
        return self.input_handler.get_key(stdscr)


def create_input_handler():
    if is_raspberry_pi():
        return RaspiInputHandler()
    elif is_linux():
        return CmdInputHandler()
    return None
