import random
import math
import wave
import struct

notes = {
    "C4": 261.63,
    "D4": 293.66,
    "E4": 329.63,
    "G4": 392.00,
    "A4": 440.00
    }

melody = []
for i in range(8):
    note = random.choice(list(notes.keys()))
    melody.append(note)

print(melody)

sample_rate = 44100
duration = 0.4
audio = []
for note in melody:
    frequency = notes[note]
    for i in range(int(sample_rate * duration)):
        time = i / sample_rate
        sound = math.sin(2 * math.pi * frequency * time)
        audio.append(int(sound * 12000))
with wave.open("my_melody.wav", "wb") as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(sample_rate)
    frames = bytearray()
    for sample in audio:
        frames.extend(struct.pack("<h", sample))
    file.writeframes(bytes(frames))

print("Your melody has been created!")
