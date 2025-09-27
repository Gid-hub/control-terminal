

def print_centered(stdscr, text):
    width = stdscr.getmaxyx()[1]
    x = (width - len(text)) // 2
    stdscr.move(stdscr.getyx()[0], x)
    stdscr.addstr(text)

def print_left_aligned(stdscr, text):
    stdscr.move(stdscr.getyx()[0], 0)
    stdscr.addstr(text)

def print_right_aligned(stdscr, text):
    width = stdscr.getmaxyx()[1]
    x = width - len(text) - 1  # -1 for padding
    stdscr.move(stdscr.getyx()[0], x)
    stdscr.addstr(text)