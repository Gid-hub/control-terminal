import curses
import time as pytime

STRING_1 = "TERMINAL LOCKED"
STRING_2 = "PLEASE CONTACT ADMINISTRATOR"
STRING_3 = "REBOOTING SYSTEM IN"
STRING_4 = "SECONDS"
STRING_5 = "REBOOTING SYSTEM"
TIMEOUT_SECONDS = 5

def print_centered(stdscr, text):
    width = stdscr.getmaxyx()[1]
    x = (width - len(text)) // 2
    stdscr.move(stdscr.getyx()[0], x)
    stdscr.addstr(text)

def run(stdscr) -> str:
    entry_time = pytime.time()
    timeout = TIMEOUT_SECONDS
    size = stdscr.getmaxyx()
    height, width = size

    while pytime.time() - entry_time < timeout:
        time_left = timeout - (pytime.time() - entry_time)

        curses.curs_set(0)  # Hide the cursor
        stdscr.clear()

        stdscr.erase()
        stdscr.move(int(height / 2 -2), 0)
        print_centered(stdscr, STRING_1)

        stdscr.move(int(height / 2), 0)
        print_centered(stdscr, STRING_2)

        stdscr.move(int(height - 3), 0)
        timeout_str = STRING_3 + " " + f"{time_left:.1f}" + " " + STRING_4
        print_centered(stdscr, timeout_str)

        pytime.sleep(0.1)
        stdscr.refresh()

    stdscr.clear()
    stdscr.addstr(int(height / 2), int(width / 2 - len(STRING_5) / 2), STRING_5)
    stdscr.refresh()
    pytime.sleep(3)  # Give a moment to see the message before exiting
    stdscr.clear()
    return "reboot"

def begin_terminal_locked():
    res = curses.wrapper(run)

    if res == "exit":
        exit(0)
        
    return res