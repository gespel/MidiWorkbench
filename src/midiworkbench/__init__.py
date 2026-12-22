import mido
import time

def main() -> None:
    print("Hello from midiworkbench!")
    print(mido.get_output_names())
    port = mido.open_output("CM1A:CM1A MIDI 1 24:0")
    while True:
        for i in range(0, 1):
            msg = mido.Message("note_on", note=60 + i*12, velocity=127)
            port.send(msg)
            time.sleep(0.4)
            msg = mido.Message("note_off", note=60 + i*12)
            port.send(msg)
            time.sleep(0.4)

if __name__ == "__main__":
    main()
