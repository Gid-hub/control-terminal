from terminal_platform import is_linux
import string_table

# Set the global language for the app (change 'en' to another code as needed)
string_table.set_language('sv')
if __name__ == "__main__":

    if is_linux():
        from terminal_handler import run
        run()

    else:
        print("Unsupported platform")
        exit(1)
    exit(0)