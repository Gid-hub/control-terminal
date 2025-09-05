import curses
import time as pytime
from input_handler import create_input_handler

HEADER_STRING_1 = "Unit5 Operations Control System (U5OCS)"
HEADER_STRING_2 = "Boiler room control terminal"
HEADER_STRING_3 = "Welcome, Mr. X"
HEADER_STRING_4 = "What do you want to do today?"

TIMEOUT_STRING_1 = "AUTOMATIC LOGOUT IN"
TIMEOUT_STRING_2 = "SECONDS"
TIMEOUT_SECONDS = 30

REBOOT_STRING = "REBOOTING SYSTEM"

MENU_START_INDEX = 6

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

def print_header(stdscr, time_left):
    size = stdscr.getmaxyx()
    height, width = size

    stdscr.move(0, 0)
    print_centered(stdscr, HEADER_STRING_1)

    stdscr.move(1, 0)
    print_centered(stdscr, HEADER_STRING_2)

    stdscr.move(3, 0)
    print_left_aligned(stdscr, HEADER_STRING_3)

    stdscr.move(4, 0)
    print_left_aligned(stdscr, HEADER_STRING_4)

    stdscr.move(int(height - 2), 0)
    timeout_str = TIMEOUT_STRING_1 + " " + f"{time_left:.1f}" + " " + TIMEOUT_STRING_2
    print_right_aligned(stdscr, timeout_str)


MENU_OPTIONS = [
    "> System Status",
    "> Perform Maintenance Checks",
    "> View System Logs",
    "> View Authorized Users",
    "> Reboot System",
    "> Log Out"
]

def print_menu(stdscr, selection):
    width = stdscr.getmaxyx()[1]

    stdscr.move(MENU_START_INDEX, 0)
    line = 0

    for option in MENU_OPTIONS:
        opt_str = f"{option}"
        padding = width - len(opt_str)
        opt_str += " " * padding

        if line == selection:
            stdscr.addstr(opt_str, curses.A_REVERSE | curses.color_pair(1))
        else:
            stdscr.addstr(opt_str)
        line += 1

def print_status(stdscr):
    stdscr.addstr(MENU_START_INDEX, 0, "> System Status:")
    stdscr.addstr(MENU_START_INDEX + 1, 0, "All systems operational.")
    stdscr.addstr(MENU_START_INDEX + 2, 0, "No errors detected.")
    stdscr.addstr(MENU_START_INDEX + 3, 0, "Last maintenance check: OK")
    stdscr.addstr(MENU_START_INDEX + 5, 0, "Press enter to return to the menu.")
    
def print_maintenance(stdscr):
    # Use a static variable to store the start time of maintenance mode
    if not hasattr(print_maintenance, "start_time"):
        print_maintenance.start_time = pytime.time()

    elapsed = pytime.time() - print_maintenance.start_time

    stdscr.addstr(MENU_START_INDEX, 0, "> Maintenance Mode:")

    if elapsed < 1.0:
        stdscr.addstr(MENU_START_INDEX + 1, 0, "Performing routine checks...")
    elif elapsed < 2.0:
        stdscr.addstr(MENU_START_INDEX + 1, 0, "Performing routine checks... Done.")
        stdscr.addstr(MENU_START_INDEX + 2, 0, "All systems are functioning within normal parameters.")
    else:
        stdscr.addstr(MENU_START_INDEX + 1, 0, "Performing routine checks... Done.")
        stdscr.addstr(MENU_START_INDEX + 2, 0, "All systems are functioning within normal parameters.")
        stdscr.addstr(MENU_START_INDEX + 4, 0, "Press enter to return to the menu.")

def print_logs(stdscr):
    if not hasattr(print_logs, "start_time"):
        print_logs.start_time = pytime.time()

    elapsed = pytime.time() - print_logs.start_time
    row = 0

    stdscr.addstr(MENU_START_INDEX + row, 0, "> System Logs:")
    row += 1
    if elapsed > 0.1:
        stdscr.addstr(MENU_START_INDEX + row, 0, "[03:01:15] INFO  - Boiler temperature stable at 85°C")
        row += 1
    if elapsed > 0.3:
        stdscr.addstr(MENU_START_INDEX + row, 0, "[05:03:42] WARN  - Pressure fluctuation detected, auto-adjusting valves")
        row += 1
    # Show a log entry with a timestamp 5 seconds before entry_time
    if elapsed > 0.5:
        log_time = pytime.strftime("%H:%M:%S", pytime.localtime(run.entry_time - 5)) if hasattr(run, "entry_time") else "12:05:22"
        stdscr.addstr(MENU_START_INDEX + row, 0, f"[{log_time}] ALERT - Multiple unauthorized access attempts blocked")
        row += 1
    if elapsed > 0.7:
        access_time = pytime.strftime("%H:%M:%S", pytime.localtime(run.entry_time)) if hasattr(run, "entry_time") else "12:05:27"
        stdscr.addstr(MENU_START_INDEX + row, 0, f"[{access_time}] INFO  - Access granted to authorized user Mr. X")
        row += 1

    # Only print the maintenance log if maintenance was performed
    if elapsed > 0.9:
        if hasattr(print_maintenance, "start_time"):
            last_maintenance_time = pytime.strftime("%H:%M:%S", pytime.localtime(print_maintenance.start_time))
            stdscr.addstr(MENU_START_INDEX + row, 0, f"[{last_maintenance_time}] INFO  - Maintenance check completed successfully")
            row += 1

    if elapsed > 1.1:
        stdscr.addstr(MENU_START_INDEX + row + 1, 0, "Press enter to return to the menu.")

def print_users(stdscr):
    stdscr.addstr(MENU_START_INDEX, 0, "> Authorized Users:")
    stdscr.addstr(MENU_START_INDEX + 1, 0, " Mr. X                [Access: Administrator]")
    stdscr.addstr(MENU_START_INDEX + 2, 0, " Dr. Helix Vortex     [Access: Scientist]")
    stdscr.addstr(MENU_START_INDEX + 3, 0, " Agent Shadowstrike   [Access: Security]")
    stdscr.addstr(MENU_START_INDEX + 4, 0, " Prof. Quantum Flux   [Access: Scientist]")
    stdscr.addstr(MENU_START_INDEX + 5, 0, " Ms. Cipher           [Access: Security]")
    stdscr.addstr(MENU_START_INDEX + 6, 0, " Dr. Tesla Storm      [Access: Engineer]")
    stdscr.addstr(MENU_START_INDEX + 7, 0, " Admin                [Access: Administrator]")
    stdscr.addstr(MENU_START_INDEX + 8, 0, " System               [Access: Core Services]")
    stdscr.addstr(MENU_START_INDEX + 10, 0, "Press enter to return to the menu.")

def run(stdscr) -> str:
    entry_time = pytime.time()
    if not hasattr(run, "entry_time"):
        run.entry_time = entry_time
    timeout = TIMEOUT_SECONDS
    size = stdscr.getmaxyx()
    height, width = size
    input_handler = create_input_handler()
    selection = 0
    options_count = len(MENU_OPTIONS)
    action = "no_action"

    stdscr.nodelay(True)

    import os
    debug_mode = os.environ.get("DEBUG") is not None
    while debug_mode or pytime.time() - entry_time < timeout:
        time_left = timeout - (pytime.time() - entry_time)

        curses.curs_set(0)  # Hide the cursor
        curses.noecho()
        stdscr.clear()
        stdscr.erase()
        
        print_header(stdscr, time_left)
        if action == "no_action":
            print_menu(stdscr, selection)
        elif action == "show_status":
            print_status(stdscr)
        elif action == "maintenance":
            print_maintenance(stdscr)
        elif action == "show_logs":
            print_logs(stdscr)
        elif action == "show_users":
            print_users(stdscr)

        key_pressed = input_handler.get_key(stdscr)

        if key_pressed == curses.KEY_UP:
            selection = (selection - 1) % options_count
        elif key_pressed == curses.KEY_DOWN:
            selection = (selection + 1) % options_count
        elif key_pressed in (ord('e'), 10, curses.KEY_ENTER):
            if action == "no_action":
                if selection == 0:
                    action = "show_status"
                elif selection == 1:
                    action = "maintenance"
                elif selection == 2:
                    action = "show_logs"
                elif selection == 3:
                    action = "show_users"
                elif selection == 4:
                    break
                elif selection == 5:
                    return "logged_out"
            else:
                action = "no_action"
    
        stdscr.refresh()
        pytime.sleep(0.1)

    stdscr.clear()
    stdscr.addstr(int(height / 2), int(width / 2 - len(REBOOT_STRING) / 2), REBOOT_STRING)
    stdscr.refresh()
    pytime.sleep(3)  # Give a moment to see the message before exiting
    stdscr.clear()
    return "reboot"

def begin_terminal_menu():
    res = curses.wrapper(run)
    if hasattr(print_maintenance, "start_time"):
        del print_maintenance.start_time
    if hasattr(run, "entry_time"):
        del run.entry_time
    if hasattr(print_logs, "start_time"):
        del print_logs.start_time

    if res == "exit":
        exit(0)
    return res