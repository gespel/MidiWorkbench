import mido
import time

class MidiWorkbench:
    def __init__(self):
        self.port = mido.open_output("CM1A:CM1A MIDI 1 24:0")

    def note_name_to_midi(self, note_name: str) -> int:
        note_map = {
            'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5,
            'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11
        }
        octave = int(note_name[-1])
        note = note_name[:-1]
        midi_number = (octave + 1) * 12 + note_map[note]
        return midi_number

    def play_note(self, note: str, length: float, wait: float):
        msg = mido.Message("note_on", note=self.note_name_to_midi(note))
        self.port.send(msg)
        time.sleep(length)
        msg = mido.Message("note_off", note=self.note_name_to_midi(note))
        self.port.send(msg)
        time.sleep(wait)

    def play_midi(self, midi_note: int, length: float, wait: float):
        pass

def main() -> None:
    print("Hello from midiworkbench!")
    print(mido.get_output_names())
    mw = MidiWorkbench()
    a = 0.08
    while True:
        mw.play_note("A0", a, a)
        mw.play_note("E1", a, a)
        mw.play_note("C1", a, a)
        mw.play_note("A1", a, a)

if __name__ == "__main__":
    main()
