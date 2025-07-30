def is_raspberry_pi():
    try:
        from gpiozero import pi_info
        return pi_info() is not None
    except (ImportError, AttributeError):
        return False

def is_linux():
    import platform
    return platform.system() == 'Linux'
