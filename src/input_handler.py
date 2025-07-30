from terminal_platform import is_raspberry_pi, is_linux

class CmdInputHandler:
    def get_key(self, stdscr):
        return stdscr.getch()

class RaspiInputHandler:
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
        return stdscr.getch()


def create_input_handler():
    if is_raspberry_pi():
        return RaspiInputHandler()
    elif is_linux():
        return CmdInputHandler()
    return None
