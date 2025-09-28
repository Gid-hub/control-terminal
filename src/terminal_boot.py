import time as pytime
import curses

def init_curses(stdscr):
    stdscr = curses.initscr()
    curses.curs_set(0)
    curses.noecho()
    stdscr.clear()
    stdscr.refresh()
    stdscr.erase()
    stdscr.nodelay(True)
    curses.start_color()
    curses.init_color(9, 1000, 600, 0)
    curses.init_pair(1, 9, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_BLACK, 9)
    stdscr.attron(curses.color_pair(1))

def run(stdscr) -> str:

    init_curses(stdscr)

    boot_lines = [
        "High Quantum Industries (TM) Boot Agent v2.3",
        "Copyright 1917 High Quantum Industries",
        "Developed for Västerås Steam Power Plant",
        "",
        "System BIOS v4.2 initializing...",
        "Performing POST... [OK]",
        "Memory check: 8192MB OK",
        "CPU: QuantumCore QX-99 detected",
        "Detecting IDE/SATA devices... [OK]",
        "Detecting USB devices... [OK]",
        "Configuring system bus... [OK]",
        "Loading kernel modules... [OK]",
        "Checking video RAM: 2048MB OK",
        "Verifying system clock... [OK]",
        "Initializing sound subsystem... [OK]",
        "Checking network interfaces... [OK]",
        "Initializing Quantum Entanglement Link... [OK]",
        "Activating Neural Interface Array... [OK]",
        "Calibrating Graviton Stabilizer... [OK]",
        "Scanning for Nanite Swarm Controller... [OK]",
        "Synchronizing ChronoSync Module... [OK]",
        "Engaging Plasma Conduit Safety... [OK]",
        "Analyzing thermodynamic flux sensors... [OK]",
        "Monitoring boiler pressure gradients... [OK]",
        "Validating heat exchanger efficiency... [OK]",
        "Initializing steam flow regulators... [OK]",
        "Calibrating quantum thermal actuators... [OK]",
        "Assessing entropy stabilization matrix... [OK]",
        "Activating cryogenic cooling systems... [OK]",
        "Domesticating null-pointer energy fields... [OK]",
        "Absorbing excess dark matter particles... [OK]",
        "Elaborating anti-gravity field... [OK]",
        "Postulating subspace harmonics... [OK]",
        "Considering extra-dimensional inputs... [OK]",
        "Contemplating metaphysical parameters... [OK]",
        "Penetrating the veil of reality... [OK]",
        "Insinuating Unit4 is better than Visma... [FAILED]",
        "Accepting this is why we cannot have nice things... [OK]",
        "Submitting to our robot overlords... [OK]",
        "Loading operational software...",
    ]
    stdscr.scrollok(True)
    max_y, max_x = stdscr.getmaxyx()
    row = 0
    for i, line in enumerate(boot_lines):
        if row >= max_y:
            stdscr.scroll(1)
            row = max_y - 1
        stdscr.move(row, 0)
        stdscr.clrtoeol()
        stdscr.addstr(row, 0, line[:max_x-1])
        stdscr.refresh()
        row += 1
        if i < len(boot_lines) - 1:
            pytime.sleep(0.15)
        else:
            pytime.sleep(0.8)
    curses.endwin()
    return "boot_complete"

def begin_terminal_boot():
        res = curses.wrapper(run)
        return res