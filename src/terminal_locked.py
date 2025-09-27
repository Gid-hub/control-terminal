
import curses
import time as pytime
import string_table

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
        print_centered(stdscr, string_table.get_string('terminal_locked'))

        stdscr.move(int(height / 2), 0)
        print_centered(stdscr, string_table.get_string('contact_admin'))

        stdscr.move(int(height - 3), 0)
        timeout_str = (
            string_table.get_string('rebooting_in')
            + " " + f"{time_left:.1f}" + " "
            + string_table.get_string('seconds')
        )
        print_centered(stdscr, timeout_str)

        pytime.sleep(0.1)
        stdscr.refresh()

    stdscr.clear()
    stdscr.addstr(
        int(height / 2),
        int(width / 2 - len(string_table.get_string('rebooting')) / 2),
        string_table.get_string('rebooting')
    )
    stdscr.refresh()
    pytime.sleep(3)  # Give a moment to see the message before exiting
    stdscr.clear()
    return "reboot"

def begin_terminal_locked():
    res = curses.wrapper(run)

    if res == "exit":
        exit(0)
        
    return res