from terminal_hack import begin_terminal_hack
from terminal_locked import begin_terminal_locked
from terminal_menu import begin_terminal_menu
from terminal_boot import begin_terminal_boot

def run():
    res = "reboot"
    while True:

        if res == "reboot":
            res = begin_terminal_boot()

        if res == "boot_complete":
            res = begin_terminal_hack()

        if res == "logged_out":
            res = begin_terminal_hack()

        if res == "locked_out":
            res = begin_terminal_locked()

        if res == "logged_in":
            res = begin_terminal_menu()
        
        if res == "exit":
            break