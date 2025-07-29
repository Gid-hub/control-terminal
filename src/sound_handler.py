import simpleaudio

class SimpleAudioHandler:
    def __init__(self, base_path='sound'):
        self.sounds = {
            'good': simpleaudio.WaveObject.from_wave_file(f'{base_path}/passgood.wav'),
            'bad': simpleaudio.WaveObject.from_wave_file(f'{base_path}/passbad.wav'),
            'dud': simpleaudio.WaveObject.from_wave_file(f'{base_path}/passdud.wav'),
            'reset': simpleaudio.WaveObject.from_wave_file(f'{base_path}/passreset.wav'),
        }
    def play(self, name):
        try:
            self.sounds[name].play()
        except Exception:
            pass