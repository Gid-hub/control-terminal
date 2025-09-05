from terminal_platform import is_raspberry_pi, is_linux
if __name__ == "__main__":
    #if is_raspberry_pi():
    #    from factories import create_raspi_game
    #    from gpiozero import Button, DigitalOutputDevice
    #    
    #    buttons = [Button(20), Button(16), Button(12), Button(13), Button(6), Button(5)]
    #    trinket_trigger = DigitalOutputDevice(26)
    #    game = create_raspi_game(buttons, trinket_trigger)
    #    game.main()
    if is_linux():
        #from factories import create_cmd_game
        #game = create_cmd_game()
        #game.main()
        from terminal_handler import run
        run()

    else:
        print("Unsupported platform")
        exit(1)
    exit(0)