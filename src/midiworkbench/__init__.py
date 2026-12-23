import mido
import random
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

    def clean(self):
        for i in range(0, 127):
            msg = mido.Message("note_off", note=i)
            self.port.send(msg)

def play_arp(arp: list, mw: MidiWorkbench, length: float):
    for n in arp:
        mw.play_note(n, length, length)

arp_a = ["C1", "G1", "E1", "C2"]  # C
arp_b = ["C#1", "G#1", "F1", "C2"]  # Dbmaj7
arp_c = ["D#1", "A#1", "G1", "C2"]  # Eb6
arp_d = ["C#1", "F1", "G#1", "C2"]  # Dbmaj7, zurück zu C

def main() -> None:
    print("Hello from midiworkbench!")
    print(mido.get_output_names())
    mw = MidiWorkbench()
    mw.clean()
    a = 60 / 90 / 4
    while True:
        for arp in (arp_a, arp_a, arp_b, arp_c, arp_d):
            play_arp(arp, mw, a)

if __name__ == "__main__":
    main()
