def is_raspberry_pi():
    try:
        from gpiozero import pi_info
        return pi_info() is not None
    except (ImportError, AttributeError):
        return False

def is_linux():
    import platform
    return platform.system() == 'Linux'

if __name__ == "__main__":
    if is_raspberry_pi():
        from factories import create_raspi_game
        from gpiozero import Button, DigitalOutputDevice
        
        buttons = [Button(20), Button(16), Button(12), Button(13), Button(6), Button(5)]
        trinket_trigger = DigitalOutputDevice(26)
        game = create_raspi_game(buttons, trinket_trigger)
        game.main()
    elif is_linux():
        from factories import create_cmd_game
        game = create_cmd_game()
        game.main()
    else:
        print("Unsupported platform")
        exit(1)
    exit(0)