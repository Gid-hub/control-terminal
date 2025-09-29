import curses
import time as pytime
from input_handler import create_input_handler
import string_table
from string_utils import print_centered, print_left_aligned, print_right_aligned

TIMEOUT_SECONDS = 30
MENU_START_INDEX = 6

def print_header(stdscr, time_left, action):
    size = stdscr.getmaxyx()
    height, width = size

    stdscr.move(0, 0)
    print_centered(stdscr, string_table.get_string('header_1'))

    stdscr.move(1, 0)
    print_centered(stdscr, string_table.get_string('header_2'))

    stdscr.move(3, 0)
    print_left_aligned(stdscr, string_table.get_string('header_3'))

    # Only print header_4 if action is not 'no_action'
    if action == 'no_action':
        stdscr.move(4, 0)
        print_left_aligned(stdscr, string_table.get_string('header_4'))

    stdscr.move(int(height)-1, 0)
    timeout_str = string_table.get_string('timeout_1') + " " + f"{time_left:.1f}" + " " + string_table.get_string('timeout_2')
    print_right_aligned(stdscr, timeout_str)


MENU_OPTIONS = [
    string_table.get_string('menu_system_status'),
    string_table.get_string('menu_maintenance'),
    string_table.get_string('menu_logs'),
    string_table.get_string('menu_users'),
    string_table.get_string('menu_reboot'),
    string_table.get_string('menu_logout'),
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
    stdscr.addstr(MENU_START_INDEX, 0, string_table.get_string('status_title'))
    stdscr.addstr(MENU_START_INDEX + 1, 0, string_table.get_string('status_ok'))
    stdscr.addstr(MENU_START_INDEX + 2, 0, string_table.get_string('status_no_errors'))
    stdscr.addstr(MENU_START_INDEX + 3, 0, string_table.get_string('status_last_maintenance'))
    stdscr.addstr(MENU_START_INDEX + 5, 0, string_table.get_string('press_enter_return'))

def print_maintenance(stdscr):
    # Use a static variable to store the start time of maintenance mode
    if not hasattr(print_maintenance, "start_time"):
        print_maintenance.start_time = pytime.time()

    elapsed = pytime.time() - print_maintenance.start_time

    stdscr.addstr(MENU_START_INDEX, 0, string_table.get_string('maintenance_title'))

    if elapsed < 1.0:
        stdscr.addstr(MENU_START_INDEX + 1, 0, string_table.get_string('maintenance_checking'))
    elif elapsed < 2.0:
        stdscr.addstr(MENU_START_INDEX + 1, 0, string_table.get_string('maintenance_done'))
        stdscr.addstr(MENU_START_INDEX + 2, 0, string_table.get_string('maintenance_ok'))
    else:
        stdscr.addstr(MENU_START_INDEX + 1, 0, string_table.get_string('maintenance_done'))
        stdscr.addstr(MENU_START_INDEX + 2, 0, string_table.get_string('maintenance_ok'))
        stdscr.addstr(MENU_START_INDEX + 4, 0, string_table.get_string('press_enter_return'))

def print_logs(stdscr):
    if not hasattr(print_logs, "start_time"):
        print_logs.start_time = pytime.time()

    elapsed = pytime.time() - print_logs.start_time
    row = 0

    stdscr.addstr(MENU_START_INDEX + row, 0, string_table.get_string('logs_title'))
    row += 1
    if elapsed > 0.1:
        stdscr.addstr(MENU_START_INDEX + row, 0, string_table.get_string('logs_boiler_temp'))
        row += 1
    if elapsed > 0.3:
        stdscr.addstr(MENU_START_INDEX + row, 0, string_table.get_string('logs_pressure_warn'))
        row += 1
    # Show a log entry with a timestamp 5 seconds before entry_time
    if elapsed > 0.5:
        log_time = pytime.strftime("%H:%M:%S", pytime.localtime(run.entry_time - 5)) if hasattr(run, "entry_time") else "12:05:22"
        stdscr.addstr(MENU_START_INDEX + row, 0, f"[{log_time}] " + string_table.get_string('logs_alert'))
        row += 1
    if elapsed > 0.7:
        access_time = pytime.strftime("%H:%M:%S", pytime.localtime(run.entry_time)) if hasattr(run, "entry_time") else "12:05:27"
        stdscr.addstr(MENU_START_INDEX + row, 0, f"[{access_time}] " + string_table.get_string('logs_access'))
        row += 1

    # Only print the maintenance log if maintenance was performed
    if elapsed > 0.9:
        if hasattr(print_maintenance, "start_time"):
            last_maintenance_time = pytime.strftime("%H:%M:%S", pytime.localtime(print_maintenance.start_time))
            stdscr.addstr(MENU_START_INDEX + row, 0, f"[{last_maintenance_time}] " + string_table.get_string('logs_maintenance'))
            row += 1

    if elapsed > 1.1:
        stdscr.addstr(MENU_START_INDEX + row + 1, 0, string_table.get_string('press_enter_return'))

def print_users(stdscr, user_list_selection=0):
    # Calculate visible range and total
    users = [
        ("P.Pfeiffer",    "mot0r_pump"),
        ("R.Bergström",   "vent1l_5kruv"),
        ("G.Betts",       "tryck_s3nsor"),
        ("A.Blomqist",    "ledning_r0r"),
        ("E.Hornedal",    "kr4ft_box"),
        ("H.Nilsson",     "sign4l_kab3l"),
        ("K.Johansson",   "lag3r_hjul"),
        ("O.Pfeiffer",    "sp4k_4rm"),
        ("R.Olsson",      "skiva_pl4tt"),
        ("T.Bergquist",   "bryt4re_lju5"),
        ("S.Gustafsson",  "skruv_mejs3l"),
        ("E.Löfgren",     "plint_koppl1ng"),
        ("V.Fridlund",    "k0ntakt_stift"),
        ("G.Eriksson",    "k4b3l_trumm4"),
        ("L.Andersson",   "r4tt_ax3l"),
        ("G.Albertsson",  "skydd_luck4"),
        ("G.Wahlström",   "bult_mutt3r"),
        ("O.Hagström",    "plugg_hyls4"),
        ("Å.Karlsson",    "ventil_fj3d3r"),
        ("S.Jonasson",    "sp0le_kyld"),
        ("B.Jonsson",     "kylare_r0r"),
        ("R.Ryden",       "mot0r_skydd"),
        ("I.Eriksson",    "kabel_slang"),
        ("C.Forslund",    "kontakt_bryt4r"),
        ("J.Jonsson",     "plint_skr1v"),
        ("P.O.Nilsson",   "l3dning_koppl1ng"),
        ("L.Anehag",      "r4tt_hjul"),
        ("B.Hellgren",    "bu17_skruv"),
        ("B.Larsson",     "plu66_lucka"),
        ("G.Stålgren",    "sp0le_trumma"),
        ("E.Nord",        "skiva_4x3l"),
        ("T.Bäckman",     "kraft_pl1nt"),
        ("Å.Tjäder",      "signal_b0x"),
        ("M.Zangelin",    "l4ger_4rm"),
        ("A.Franzén",     "ledning_fj3d3r"),
        ("L.Björkman",    "m0t0r_kylning"),
        ("A.Liljeborg",   "k0ntakt_slang"),
        ("S.Hallberg",    "bryt4re_stift"),
        ("H.Pettersson",  "spak_pl4tt"),
        ("R.Westerlund",  "5kydd_hju1"),
        ("H.Bokvist",     "r4tt_mutt3r"),
        ("Bokgren",       "c0ld_play"),
        ("N.Dahlbäck",    "plint_hyl54"),
        ("B.Eriksson",    "bult_koppl1ng"),
        ("N.Wegemo",      "kr4f7_lucka"),
        ("E.Zettergren",  "signal_trumma"),
        ("M.Centerskog",  "sp013_b0x"),
        ("H.Backéus",     "skruv_fj3d3r"),
        ("B.Björk",       "ledning_mejs3l"),
        ("G.Rönngren",    "kontakt_r0r"),
        ("S.Lindberg",    "m0t0r_stif7"),
        ("A.Lind",        "kr4f7_hyl54"),
        ("L.Björk",       "p1u66_5kydd"),
        ("T.Danielsson",  "bu17_ky1"),
        ("I.Gradin",      "r4tt_b0x"),
        ("O.Jakobsson",   "5p4k_luck4"),
    ]
    max_visible = 10
    users_len = len(users)
    start_idx = user_list_selection
    end_idx = min(start_idx + max_visible, users_len)

    # Display range as [x-y/total], 1-based
    range_str = f"[{start_idx+1}-{end_idx}/{users_len}]"
    stdscr.addstr(MENU_START_INDEX, 0, f"{string_table.get_string('viewing_authorized_users')} {range_str}")
    MENU_INDEX = MENU_START_INDEX + 3
    stdscr.addstr(MENU_START_INDEX+2, 0, string_table.get_string('user_password_header'))

    # Calculate column for triangle indicators (right of password column)
    triangle_col = 0

    # Blinking up triangle if not at top
    if start_idx > 0:
        try:
            stdscr.addstr(MENU_INDEX, triangle_col, "▲", curses.A_BLINK | curses.color_pair(1))
        except Exception:
            try:
                stdscr.addstr(MENU_INDEX, triangle_col, "^", curses.A_BLINK | curses.color_pair(1))
            except Exception:
                pass  # Some terminals may not support blink or unicode

    for i, (user, pwd) in enumerate(users[start_idx:end_idx]):
        stdscr.addstr(MENU_INDEX + i, 2, f"{user:<20} {pwd}")

    # Blinking down triangle if not at bottom
    if end_idx < users_len:
        try:
            stdscr.addstr(MENU_INDEX + max_visible - 1, triangle_col, "▼", curses.A_BLINK | curses.color_pair(1))
        except Exception:
            pass

    # Always show press_enter_return at a fixed position
    stdscr.addstr(MENU_INDEX + max_visible + 1, 0, string_table.get_string('press_enter_return'))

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
    user_list_selection = 0

    stdscr.nodelay(True)

    import os
    debug_mode = os.environ.get("DEBUG") is not None
    while debug_mode or pytime.time() - entry_time < timeout:
        time_left = timeout - (pytime.time() - entry_time)

        curses.curs_set(0)  # Hide the cursor
        curses.noecho()
        stdscr.clear()
        stdscr.erase()

        print_header(stdscr, time_left, action)
        if action == "no_action":
            print_menu(stdscr, selection)
        elif action == "show_status":
            print_status(stdscr)
        elif action == "maintenance":
            print_maintenance(stdscr)
        elif action == "show_logs":
            print_logs(stdscr)
        elif action == "show_users":
            print_users(stdscr, user_list_selection)

        key_pressed = input_handler.get_key(stdscr)

        if action == "show_users":
            users_len = 56  # number of users in the list
            max_visible = 10
            if key_pressed == curses.KEY_UP:
                if user_list_selection > 0:
                    user_list_selection -= 1
            elif key_pressed == curses.KEY_DOWN:
                if user_list_selection < users_len - max_visible:
                    user_list_selection += 1
            elif key_pressed in (ord('e'), 10, curses.KEY_ENTER):
                action = "no_action"
        else:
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
    stdscr.addstr(
        int(height / 2),
        int(width / 2 - len(string_table.get_string('rebooting')) / 2),
        string_table.get_string('rebooting')
    )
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